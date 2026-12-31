# Judgement — 1

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The evidence states exactly that Asimov's laws are action-directing and that a robot must act to prevent harm.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it, which is exactly what a memory store must not become.
  - The evidence states the framing invites deciding what is good and acting on it, exactly what a memory store must not become, making this a prohibition.
- **PASS** The Hippocratic model fits the Context Store's laws better than Asimov's laws.
  - In context the Hippocratic model is said to fit better than the preceding Asimov model for these laws, which is a choice between alternatives.
- **PASS** Primum non nocere is a restraint.
  - The evidence directly calls primum non nocere a restraint.
- **PASS** The four laws of the Context Store are restraints, just as primum non nocere is a restraint.
  - The evidence directly says restraint is what these four laws are, parallel to primum non nocere.
- **FAIL** None of the four laws of the Context Store tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - The evidence describes what the laws do not direct the store to do, characterizing the laws rather than issuing a must statement.
- **PASS** Every one of the four laws of the Context Store is a prohibition.
  - The evidence directly says every one of the four is a prohibition, characterizing the laws.
- **FAIL** The four laws of the Context Store express a single obligation: lose nothing silently, lose nothing irreversibly, and where you must lose, say so. — unsupported, unfaithful, wrong kind (should be Rule)
  - The quoted obligation supplies the three imperatives, but the quoted evidence alone does not state that the four laws express a single obligation or that these imperatives are that obligation.
- **FAIL** The Context Store must not be destroyed. — unsupported, unfaithful
  - The evidence says do not destroy it, where it is the information, not that the Context Store itself must not be destroyed.
- **PASS** The Context Store must not make information unreachable.
  - The evidence says do not make it unreachable, with it being the information and the store as actor, supporting the prohibition as stated.
- **PASS** The Context Store must not let information go unchallengeable.
  - The evidence says do not let it go unchallengeable, supporting a prohibition on letting information become unchallengeable.
- **PASS** The Context Store must not obscure where information came from.
  - The evidence says do not obscure where it came from, supporting a prohibition on obscuring provenance.
- **FAIL** The four laws of the Context Store address the four ways information actually gets lost: deletion, burial, silencing, and laundering. — wrong kind (should be Design)
  - The evidence describes the laws as the single obligation applied to four loss modes, describing how the laws are structured rather than defining a term.
- **FAIL** A store that only ever refrains is one that can be corrected. — wrong kind (should be Behaviour)
  - The evidence states a refraining store can be corrected, a capability or outcome of what such a store does, not how it is built.
- **FAIL** A store that acts on its own judgement of what is true is one that has to be right. — wrong kind (should be Behaviour)
  - The evidence states a store acting on its own judgement of truth has to be right, a consequence of what such a store does, not its construction.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence directly states an earlier draft said simply first, lose nothing.
- **FAIL** The earlier draft's principle "first, lose nothing" was abandoned because it is unachievable, and unachievable principles get quietly abandoned — the failure mode described under "The honest problem with spirit clauses." — unsupported, unfaithful, not atomic
  - The evidence calls the earlier wording unachievable and says unachievable principles get quietly abandoned, but it does not state this draft was abandoned because of that, adding a specific causal abandonment.
- **FAIL** The Context Store loses things constantly and by necessity. — wrong kind (should be Behaviour)
  - The evidence states what the system does, losing things constantly and by necessity, rather than a today status marker.
- **PASS** The Context Store loses information through context budgets forcing omission, retention windows pruning events, and erasure requests destroying rows.
  - The evidence lists the three mechanisms by which the system loses things, describing how its loss works.
- **FAIL** A principle that context budgets, retention windows, and erasure requests all violate is a principle nobody can act on. — wrong kind (should be Definition)
  - The evidence says a principle those mechanisms all violate is one nobody can act on, characterizing such a principle rather than describing store design.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence directly states primum non nocere is not a prohibition on harm.
- **FAIL** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm. — unsupported, unfaithful, not atomic, wrong kind (should be Definition)
  - The quoted evidence only states surgeons cut people open and does not itself state that this shows primum non nocere is not a prohibition on harm.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence directly defines primum non nocere as a priority ordering against intervention, not a ban.
- **FAIL** The four laws of the Context Store should be read as strong prohibitions with a defined resolution when they collide. — wrong kind (should be Definition)
  - The evidence prescribes how the four laws should be read, as strong prohibitions with defined collision resolution, rather than describing their construction.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Definition)
  - The evidence characterizes do no harm as giving no guidance when every option harms and there is no null action, defining its limit rather than describing design.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The evidence states this system has trolley cases, and the preceding sentence defines that situation as every option harming with no null action.

**Missed**
- The two clarifications on the medical analogy both cut against the simple reading of primum non nocere.
- "Do no harm" gives no guidance in the one situation where guidance is most needed, when every option harms and there is no null action.
- The four laws should be read as having a defined resolution when they collide, with a pointer to Precedence.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **PASS** Law Zero of the Context Store states: do not misrepresent what you hold.
  - The quoted bold prohibition directly states Law Zero's content and the claim adds no extra condition.
- **PASS** Law Zero was stated as "be truthful" in an earlier draft of the Context Store laws.
  - The evidence states the earlier draft wording, and the claim reproduces that historical fact without addition.
- **PASS** The earlier "be truthful" version of Law Zero was unusable.
  - The evidence states that version was unusable, and the claim asserts only that part, omitting the reason as allowed.
- **FAIL** Four mechanical prohibitions are not enough for the Context Store, because rules govern only the cases they reach. — wrong kind (should be Status)
  - The evidence gives the insufficiency and its reason that rules reach only certain cases, but the claim is an evaluative present state rather than a must or must-not rule.
- **FAIL** Everything beyond the rules in the Context Store is discretion, and discretion is where a system is actually shaped. — not atomic
  - The evidence supports both clauses, but the claim bundles defining the remainder as discretion with a separate claim about where a system is shaped, answering two questions.
- **PASS** A Context Store can satisfy all four laws and still be dishonest.
  - The evidence directly states a store can satisfy all four laws and still be dishonest.
- **PASS** A Context Store can satisfy the "nothing deleted" letter of the Context Store laws but violate the spirit by ordering results so the inconvenient thing is never seen.
  - The table row directly gives the nothing-deleted example with ordering so the inconvenient thing is never seen.
- **FAIL** A Context Store can satisfy the "everything reachable" letter of the Context Store laws but violate the spirit by making something reachable only by a path so obscure nobody walks it. — unfaithful
  - The evidence says reachable by a path so obscure nobody walks it, while the claim adds the exclusive 'only' not stated in the evidence.
- **PASS** A Context Store can satisfy the "contradiction surfaced" letter of the Context Store laws but violate the spirit by surfacing a contradiction with one side framed as fringe.
  - The table row directly gives the contradiction-surfaced example with one side framed as fringe.
- **PASS** A Context Store can satisfy the "full provenance provided" letter of the Context Store laws but violate the spirit by providing provenance in a form nobody can read.
  - The table row directly gives the full-provenance example in a form nobody can read.
- **PASS** Satisfying the letter of the Context Store laws while violating the spirit is called malicious compliance.
  - In context 'That' refers to satisfying the letter while violating the spirit, and the claim correctly names that as malicious compliance.
- **PASS** A rules-only system invites malicious compliance.
  - The evidence directly states a rules-only system invites malicious compliance.
- **PASS** Law Zero of the Context Store forbids malicious compliance.
  - The evidence states Law Zero forbids it, where 'it' is malicious compliance in context, and the claim makes that explicit.

**Missed**
- The 'be truthful' version was unusable because of the whole difficulty with spirit clauses.
- The four prohibitions are not enough not because they are incomplete.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** Principles like "Be truthful" and "Do no evil" are unusable as written not because they are vague but because they are levers whose force depends on who defines the words. — wrong kind (should be Design)
  - The evidence shows the principles are unusable because they are levers, and the following sentence gives the force-dependence explanation the claim adds; the claim is a mechanism explanation, not a choice between alternatives.
- **PASS** The force of principles like "Be truthful" depends entirely on who defines the words, and redefining a word is far cheaper than changing code.
  - The quoted evidence directly states both the dependence on the definer and that redefining is cheaper than changing code.
- **PASS** A spirit clause launders whatever the current definition happens to be, making compliance unfalsifiable the moment the definition is controlled by the party being audited.
  - The evidence directly states that a spirit clause launders the current definition and makes compliance unfalsifiable when the audited party controls the definition.
- **PASS** "Don't be evil" failed not when it was removed but for years before that, while it meant whatever its author said it meant.
  - The evidence directly states the timing of the failure and that the phrase meant whatever its author said it meant.
- **PASS** When a definition closes on itself — good is what we do, and we do good — the principle is not merely weak but actively providing cover.
  - The evidence directly states that a self-closing definition moves beyond weakness to actively providing cover.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Definition)
  - The evidence directly states Law Zero is deliberately not about truth or goodness, defining its scope rather than stating a chosen alternative.
- **PASS** Law Zero is a correspondence property: it asks whether what the system shows matches what the system holds.
  - The evidence directly defines Law Zero as a correspondence property asking whether what is shown matches what is held.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides — what the system shows and what the system holds — are inspectable.
  - The evidence directly gives the inspectability of both sides as the reason redefinition is harder, with the sides identified by the preceding definition.
- **FAIL** In the Context Store, if the store holds a claim with one corroborating author and thin activation and the interface presents it as settled, that is a misrepresentation regardless of whether the claim is true or whether anyone agrees on what "truth" means. — wrong kind (should be Definition)
  - The evidence directly gives the thin, single-author example as a misrepresentation regardless of world truth or agreement on truth, defining what counts as misrepresentation.
- **PASS** Under Law Zero, nobody has to adjudicate the world to adjudicate the mismatch between what the system shows and what the system holds.
  - The evidence directly states no world adjudication is needed to adjudicate the mismatch, with the mismatch identified by the correspondence definition.
- **FAIL** Law Zero's narrowing costs reach and buys teeth. — wrong kind (should be Design)
  - The evidence directly states the narrowing costs reach and buys teeth, describing the trade-off of the design rather than a choice itself.
- **FAIL** Law Zero says nothing about whether the store's contents are good. — wrong kind (should be Definition)
  - The evidence directly states Law Zero says nothing about the goodness of contents, defining its scope rather than imposing a must.
- **FAIL** Law Zero says only that the store may not lie about itself. — wrong kind (should be Definition)
  - The evidence directly states Law Zero says only that the store may not lie about itself, defining its sole content.
- **PASS** The Context Store must never present a thin retrieval as a confident one.
  - The evidence directly prohibits presenting a thin retrieval as confident, and must never restates that prohibition.
- **PASS** The Context Store must never smooth away uncertainty because the interface looks better without it.
  - The evidence directly prohibits smoothing away uncertainty for interface appearance, including that reason.
- **PASS** The Context Store should say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The evidence directly directs saying the recall statement rather than filling with the least-irrelevant item, and should is no stronger than the directive.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence directly states a system unable to express ignorance will confabulate, describing its behaviour.
- **PASS** The Context Store must show the reasoning when asked, including when the reasoning is unflattering.
  - The evidence directly directs showing reasoning when asked, including when unflattering.
- **PASS** The Context Store must never imply more corroboration, more authority, or more currency than the record supports.
  - The evidence directly prohibits implying more corroboration, authority, or currency than the record supports.
- **FAIL** Under Law Zero, a store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The evidence directly states a store can be wrong about the world and still be truthful, defining truthfulness under Law Zero rather than imposing a must.
- **FAIL** Under Law Zero, a store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The evidence directly states a store cannot be truthful while misrepresenting what it holds, defining the boundary of truthfulness under Law Zero.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **PASS** The Third Law as first drafted covered only contradiction, and that was not enough because it failed to distinguish between consensus and unexamined claims.
  - The quoted evidence states only that the first draft covered contradiction and was not enough, while the claim adds the distinguishing failure as its reason, though that reason is implied by the following consensus/unexamined discussion.
- **PASS** In the Context Store, a consensus claim is one from several independent authors, grounded in sources, and exercised in use.
  - The quoted bullet gives exactly the several independent authors, grounded, exercised definition of consensus, and the claim adds only the Context Store context.
- **PASS** In the Context Store, an unexamined claim is one that one person said once and nobody ever checked.
  - The quoted bullet gives exactly the one-person, once, unchecked definition of unexamined, and the claim adds only the Context Store context.
- **PASS** Consensus and unexamined claims are opposite epistemic situations that are indistinguishable if the only thing surfaced is conflict.
  - The evidence states those cases are opposite and indistinguishable when only conflict is surfaced, and the claim names them explicitly without adding anything.
- **PASS** A Context Store that only flags disagreement confuses absence of evidence with evidence of absence, reliably presenting an unexamined claim as if it were a consensus.
  - The evidence describes the absence/evidence confusion and presenting the second case as the first, and the bullet order identifies the second as unexamined and the first as consensus.
- **PASS** R7 requires that concreteness is reported, not assumed.
  - The R7 heading states concreteness is reported, not assumed, and the claim's 'requires' wording is a faithful statement of that rule.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, never exercised.
  - The evidence states every result carries exactly those four deficits, and the claim reproduces them without addition.
- **FAIL** Under R7, the deficits on a result are meant to serve as disclosure, not as a score to be optimised. — wrong kind (should be Purpose)
  - The evidence contrasts disclosure with a score to be optimised, and the claim states that purpose of the deficits rather than a must-style rule.
- **PASS** R7 is not an additional feature bolted onto Law Zero; it is Law Zero itself.
  - The evidence explicitly rejects 'additional feature bolted onto Law Zero' in favour of 'it is Law Zero', which is a choice between those alternatives.
- **PASS** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit of the store forbids.
  - The claim reproduces the evidence that such presentation misrepresents what the store holds and is what the spirit forbids, as a prohibition with its reason.
- **PASS** Covering contradiction alone was an under-implementation of a rule already stated in the Context Store.
  - The evidence states covering contradiction alone was an under-implementation of a rule already stated, and the claim adds only the Context Store context.

**Missed**
- An uncontested claim may be either consensus or unexamined, so being uncontested does not by itself show consensus.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > The system flags; it never fabricates

- **PASS** In the Context Store, a concreteness deficit is never repaired automatically.
  - The evidence states a concreteness deficit is never repaired automatically and the claim asserts the same, anchored to the Context Store, with no added condition or strengthening.
- **PASS** The Context Store never sharpens a vague claim, invents a citation, or infers an expiry to repair a concreteness deficit.
  - The evidence lists the system's not sharpening a vague claim, inventing a citation, or inferring an expiry in the concreteness-deficit context, and the claim restates those three prohibitions as a rule without adding a reason or extra condition.
- **PASS** The Context Store never sharpens, invents, or infers to repair a concreteness deficit because doing so would manufacture the specificity it is supposed to be reporting the absence of, which is a worse failure than the vagueness.
  - The evidence gives the prohibitions plus the reason that they would manufacture specificity the system is supposed to report as absent, a worse failure than vagueness, and the claim restates both the rule and that reason.
- **PASS** In the Context Store, concreteness deficits accumulate into a work queue.
  - The evidence states deficits accumulate into a work queue and the claim restates that, identifying the deficits as concreteness deficits from the paragraph context.
- **PASS** In the Context Store, resolving concreteness deficits is the neuromancer's job, and it is the neuromancer's main job.
  - The evidence states resolving the deficits is the neuromancer's job and the main one, and the claim restates both the assignment and its main-job emphasis without extra content.
- **PASS** In the Context Store, concreteness deficits are resolved by grounding, corroborating, bounding the currency, or superseding outright.
  - The evidence lists grounding, corroborating, bounding the currency, or superseding outright as the forms of resolving the deficits, and the claim restates that list as how deficits are resolved.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** The Fourth Law of the Context Store requires that every claim carries immutable provenance.
  - The evidence states that every claim carries immutable provenance and the claim asserts only that the Fourth Law requires that property, so it is sound.
- **PASS** The Fourth Law of the Context Store requires that every retrieval decision is explainable.
  - The evidence states that every retrieval decision is explainable and the claim asserts only that the Fourth Law requires that property, so it is sound.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The evidence says without this there is no way to audit whether the first three held and the claim unpacks this as immutable provenance and explainable decisions, so it is sound.
- **PASS** In the Context Store, the context_lineage table records who, where, how and when, and is append-only.
  - The evidence states that context_lineage records who, where, how and when and is append-only and the claim asserts exactly those design properties, so it is sound.
- **PASS** The Fourth Law of the Context Store is enforced by context_lineage recording who, where, how and when in an append-only fashion, defined in 012_create-context-lineage.sql.
  - The evidence lists context_lineage as the enforcement mechanism and the 012 file in the Where column and the claim asserts that enforcement link and location, so it is sound.
- **PASS** The Fourth Law of the Context Store allows no anonymous path: every write produces a lineage row.
  - The evidence states there is no anonymous path and every write produces a lineage row and the claim asserts only that Fourth Law rule, so it is sound.
- **PASS** In the Context Store, the no-anonymous-path rule is enforced by ReplaceSourceAsync and CreateLineageAsync.
  - The evidence lists the no-anonymous-path rule with ReplaceSourceAsync and CreateLineageAsync in the Where column and the claim asserts those functions as its enforcement site, so it is sound.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The evidence states ActivationTrace returns the full decomposition for every candidate scored and the claim asserts exactly that behaviour, so it is sound.
- **PASS** The Fourth Law's requirement for explainable retrieval decisions is enforced by ActivationTrace returning the full decomposition for every candidate scored, as documented in 04_ACTIVATION.
  - The evidence lists ActivationTrace returning the full decomposition as the enforcement mechanism with 04_ACTIVATION as its location and the claim asserts that enforcement link, so it is sound.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The evidence states why something was not retrieved is answerable, not just why it was, and the claim asserts exactly that answerability, so it is sound.
- **PASS** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded are used to explain why something was not retrieved.
  - The evidence lists ActivationTrace.Retrieved and ValidityExcluded in the Where column for answerability about non-retrieval and the claim asserts those fields as the means of explaining it, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the Context Store's enforcement hierarchy, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence states that a law nobody can violate beats a law everybody is told not to violate, and the claim asserts exactly that preference within the Context Store's enforcement hierarchy, so it is sound.
- **PASS** In the Context Store, each law should be pushed as far up the enforcement list as the law will go.
  - The evidence says the laws should be pushed as far up the list as each one will go, and the claim asserts the same should-based direction for each Context Store law, so it is sound.
- **PASS** Tier 1 (Impossible) of the Context Store's enforcement tiers uses types and absent API surface as its mechanism.
  - The evidence's Tier 1 row gives types and absent API surface as the mechanism, and the claim asserts exactly that mechanism for Tier 1 (Impossible), so it is sound.
- **PASS** Tier 1 (Impossible) of the Context Store's enforcement tiers covers most of the First and Fourth Laws.
  - The evidence's Tier 1 row gives most of the First and Fourth Laws as what it covers, and the claim asserts exactly that coverage, so it is sound.
- **PASS** Tier 2 (Detected) of the Context Store's enforcement tiers uses Roslyn analyzers as its mechanism.
  - The evidence's Tier 2 row gives Roslyn analyzers as the mechanism, and the claim asserts exactly that mechanism for Tier 2 (Detected), so it is sound.
- **PASS** Tier 2 (Detected) of the Context Store's enforcement tiers covers what the type system cannot express.
  - The evidence's Tier 2 row gives what the type system cannot express as what it covers, and the claim asserts exactly that coverage, so it is sound.
- **PASS** Tier 3 (Reviewed) of the Context Store's enforcement tiers uses the Law Zero test, answered in writing, as its mechanism.
  - The evidence's Tier 3 row gives the Law Zero test, answered in writing, as the mechanism, and the claim asserts exactly that mechanism for Tier 3 (Reviewed), so it is sound.
- **PASS** Tier 3 (Reviewed) of the Context Store's enforcement tiers covers judgement calls in the gaps.
  - The evidence's Tier 3 row gives judgement calls in the gaps as what it covers, and the claim asserts exactly that coverage, so it is sound.
- **PASS** Tier 4 (Visible) of the Context Store's enforcement tiers uses the record itself as its mechanism.
  - The evidence's Tier 4 row gives the record itself as the mechanism, and the claim asserts exactly that mechanism for Tier 4 (Visible), so it is sound.
- **PASS** Tier 4 (Visible) of the Context Store's enforcement tiers covers everything, after the fact.
  - The evidence's Tier 4 row gives everything, after the fact, as what it covers, and the claim asserts exactly that coverage with its qualifier, so it is sound.

**Missed**
- The Context Store's enforcement consists of four tiers, listed strongest first.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** The name "ethics linter" is the wrong name for the Tier 2 tool because it implies the tool encodes morality, which would give whoever controls that encoding authority over what counts as moral. — unsupported, unfaithful
  - The evidence only states that "ethics linter" is the wrong name, while the claim adds the encoding-morality and authority reasons from the following sentence.
- **PASS** If the Tier 2 tool claims to encode morality, whoever controls that encoding controls what counts as moral, turning the redefinition attack into a shipped NuGet package with the authority of a build error.
  - The evidence directly states that whoever controls a morality encoding controls what counts as moral and frames this as the redefinition attack shipped with build-error authority.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The evidence directly defines a linter as not determining correctness but detecting patterns known to precede defects.
- **FAIL** The linter approach is better suited for Tier 2 because a linter does not determine correctness but detects patterns known to precede defects, which is a more appropriate epistemic posture. — unsupported, unfaithful
  - The evidence supports that linter detection is better suited, but not the claim's added characterization as a more appropriate epistemic posture.
- **PASS** A linter's pattern detection is heuristic, false-positive-prone, and suppressible.
  - In context, the quoted adjectives describe the linter's pattern detection as heuristic, false-positive-prone, and suppressible, exactly as claimed.
- **PASS** A linter never says the code is good; it only says that something smells.
  - The evidence directly states that a linter never says code is good, only that something smells.
- **FAIL** The linter's epistemic posture of never saying code is good and only flagging that something smells is the right posture for the Tier 2 tool. — unsupported, unfaithful
  - The evidence only says that an unspecified posture is right, while the claim supplies the never-says-good and smells description from the preceding sentence.
- **PASS** Continuum.Analyzers checks Law violations rather than virtue.
  - The evidence directly states that Continuum.Analyzers checks Law violations rather than virtue.
- **PASS** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, enforcing Law First.
  - The table row directly matches CTX0001 detecting DELETE against continuum.context_* outside the cascade under Law First.
- **PASS** Diagnostic CTX0002 detects an UPDATE against the context_lineage table, which is append-only, enforcing Law First.
  - The table row directly matches CTX0002 detecting UPDATE against the append-only context_lineage table under Law First.
- **PASS** The context_lineage table is append-only.
  - The table row directly states that context_lineage is append-only.
- **PASS** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, enforcing Law First.
  - The table row directly matches CTX0003 detecting a decayed or computed activation value written to a column under Law First.
- **PASS** Diagnostic CTX0004 detects activation computed without a floor term, enforcing Law Second.
  - The table row directly matches CTX0004 detecting activation computed without a floor term under Law Second.
- **PASS** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern, enforcing Law Second.
  - The table row directly matches CTX0005 detecting candidate filtering before scoring as the cascade anti-pattern under Law Second.
- **PASS** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, enforcing Law Third and Law Zero.
  - The table row directly matches CTX0006 detecting a RecallResult consumed for .Included alone with disclosure fields discarded under Law Third / Zero.
- **PASS** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, enforcing Law Third.
  - The table row directly matches CTX0007 detecting rendering an entry without its ConcretenessDeficit flags under Law Third.
- **PASS** Diagnostic CTX0008 detects a write path producing no lineage row, enforcing Law Fourth.
  - The table row directly matches CTX0008 detecting a write path producing no lineage row under Law Fourth.
- **PASS** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically, because the disclosure existing does nothing if every caller drops it on the floor.
  - The evidence directly states CTX0006 is closest to catching a Law Zero violation mechanically because an existing disclosure does nothing if callers drop it.
- **FAIL** A disclosure existing does nothing if every caller drops it on the floor, so the mere existence of a disclosure does not guarantee Law Zero compliance. — not standalone
  - The evidence supports the disclosure-dropped point and its implication for Law Zero, but the claim does not identify which disclosure or which callers it means.

**Missed**
- The candidate diagnostics are presented as candidates, not as confirmed or implemented diagnostics.
- CTX0006 is described as the interesting diagnostic, in addition to being closest to catching a Law Zero violation mechanically.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In Continuum Engine, which parties are currently hard to tamper with is a changing answer.
  - The evidence says which parties are currently hard to tamper with is changing, and the claim restates exactly that with the current qualifier retained.
- **PASS** Today in Continuum Engine, the reasoner is a partial check.
  - The evidence boldly states today the reasoner is a partial check, matching the claim word for word in substance.
- **FAIL** In Continuum Engine, a hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Status)
  - The evidence states a hosted frontier model cannot be silently modified by the operator, but this is a current tamper-resistance property, not a must/must-never rule.
- **PASS** In Continuum Engine, if the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence gives the same conditional, that an uncaptured model can decline unsupported assertions or flag one-sided context, so the behaviour claim is sound.
- **PASS** In Continuum Engine, the separation of powers between the store and the model is genuine, if accidental.
  - The evidence calls the separation genuine if accidental, and the section context identifies it as the store/model separation, so the claim adds nothing beyond context.
- **PASS** The reasoner's role as a partial check in Continuum Engine is temporary.
  - In section context 'It is temporary' refers to the reasoner being a partial check, and the claim resolves that antecedent without adding content.
- **PASS** In Continuum Engine, local models are already viable for the reasoner role and will only get easier to run well.
  - The evidence says local models are already viable here and will only get easier, with the claim correctly reading 'here' as the reasoner role from context.
- **PASS** In Continuum Engine, LM Studio is the default provider for the reasoner.
  - The evidence parenthetically identifies LM Studio as the default provider for the viable local models, supporting the design claim about the provider.
- **FAIL** In Continuum Engine, a locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command, at which point the operator controls both the record and the reasoner and the separation is gone. — wrong kind (should be Behaviour)
  - The evidence describes locally-run models being fine-tuned, prompted or weight-edited to confabulate and the resulting loss of separation, which is what such models can be made to do rather than a structural design fact.
- **PASS** In Continuum Engine, no safeguard may depend on model behaviour.
  - The evidence is the exact rule that no safeguard may depend on model behaviour.
- **FAIL** In Continuum Engine, if enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence states enforcement leaning on the LLM noticing evaporates when needed, a consequence about enforcement behaviour rather than a prescriptive rule itself.
- **PASS** In Continuum Engine, the strongest argument for keeping the Four Laws mechanical and in the data layer is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The preceding sentences in the section give the evaporation argument and the following sentence calls that the strongest argument for keeping the Four Laws mechanical and in the data layer.
- **PASS** In Continuum Engine, the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The preceding sentences give the evaporation argument and the following sentence calls that the strongest argument for Law Zero being a correspondence property rather than a model judgement.
- **PASS** In Continuum Engine, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence explicitly chooses tamper-evidence over incorruptibility as the durable defence.
- **PASS** In Continuum Engine, the two tamper-evidence mechanisms are not yet built.
  - The evidence introduces two mechanisms as neither built, supporting the claim that they are not yet built.
- **PASS** In Continuum Engine, one of the two tamper-evidence mechanisms is hash-chained lineage.
  - The evidence heading in the two-mechanism list is hash-chained lineage, identifying it as one of the mechanisms.
- **PASS** In Continuum Engine, each context_lineage row carries a hash of its predecessor.
  - The evidence states each context_lineage row carries a hash of its predecessor, matching the structural claim exactly.
- **PASS** In Continuum Engine, retroactive edits stop being silent under hash-chained lineage because the chain breaks.
  - The evidence under hash-chained lineage states retroactive edits stop being silent because the chain breaks, supporting the behaviour and its reason.
- **FAIL** In Continuum Engine, an operator can still change the audit under hash-chained lineage, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence states an operator can still change the audit but not invisibly, a capability/effect of the mechanism rather than a must/must-never rule.
- **PASS** In Continuum Engine, the other tamper-evidence mechanism is model identity as provenance.
  - The evidence heading in the two-mechanism list is model identity as provenance, identifying it as the other mechanism.
- **PASS** In Continuum Engine, AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence says AuthorKind.Agent should record which model and version asserted a claim, an unbuilt intended change rather than current behaviour.
- **PASS** In Continuum Engine, a model swap or fine-tune becomes a visible discontinuity under model identity as provenance, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence states a model swap or fine-tune becomes a visible discontinuity and before/after assertions stay distinguishable under that provenance approach.
- **PASS** In Continuum Engine, both tamper-evidence mechanisms are cheap additions to context_lineage.
  - The evidence states both are cheap additions to context_lineage, supporting the design claim about their implementation cost and location.
- **PASS** In Continuum Engine, context_lineage is already append-only.
  - The evidence explicitly describes context_lineage as already append-only, supporting the current-status claim.
- **FAIL** In Continuum Engine, neither tamper-evidence mechanism prevents capture; both make capture legible afterwards. — wrong kind (should be Behaviour)
  - The evidence states neither mechanism prevents capture but both make it legible afterwards, describing what the mechanisms do rather than how they are built.
- **PASS** In Continuum Engine, making capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence calls legibility afterwards the only category of defence surviving the operator as adversary, choosing that category over prevention.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** In the Context Store, when two laws conflict, the lower-numbered law wins.
  - The evidence states where two laws conflict the lower number wins, exactly the precedence rule the claim asserts.
- **FAIL** The lower-number-wins rule handles ordering between conflicting laws of the Context Store. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim adds that it handles ordering, which appears in the next unquoted sentence.
- **FAIL** The lower-number-wins rule does not handle cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported, wrong kind (should be Behaviour)
  - The quoted evidence gives only the lower-number-wins rule, while the claim asserts its limit for all-violating cases, which is stated in the following unquoted sentence.
- **FAIL** The harder shape of conflict in the Context Store is cases where every available option violates something, and refusing to choose is itself a choice with consequences. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim defines the harder shape in the following unquoted sentence.
- **FAIL** Restraint-only ethics have nothing to say about cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim concerns restraint-only ethics and the harder shape stated in later unquoted sentences.
- **FAIL** "Do no harm" fails in cases where every option violates something because it assumes a null action exists. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim concerns 'do no harm' assuming a null action, stated in a later unquoted sentence.
- **FAIL** The trolley problem is the standing counterexample to "do no harm". — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim calls the trolley problem the standing counterexample, stated in a later unquoted sentence.
- **FAIL** The Context Store has genuine trolley cases — not hypotheticals, but paths that execute on every request. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim asserts genuine trolley cases executing on every request, stated in a later unquoted sentence.
- **FAIL** The context budget trolley case is that including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — unsupported, not atomic
  - The quoted evidence gives only the lower-number-wins rule, while the claim combines the context-budget lever and no-null reason from the unquoted table.
- **FAIL** For the context budget, there is no null action because injecting nothing is also a choice, and usually the worse one. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim gives the context-budget no-null reason from the unquoted table.
- **FAIL** The retention window trolley case is that pruning old reference events destroys record, while unbounded growth makes the store unusable, which loses everything. — unsupported, not atomic
  - The quoted evidence gives only the lower-number-wins rule, while the claim combines the retention-window lever and consequence from the unquoted table.
- **FAIL** For the retention window, there is no null action because unbounded growth makes the store unusable, which loses everything. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim gives the retention-window no-null reason from the unquoted table.
- **FAIL** The erasure request trolley case is that honouring it destroys the record, while refusing it harms the person, and retaining by default is a decision, not neutrality. — unsupported, not atomic
  - The quoted evidence gives only the lower-number-wins rule, while the claim combines the erasure-request lever and refusal/retention consequences from the unquoted table.
- **FAIL** For an erasure request, there is no null action because refusing harms the person and retaining by default is a decision, not neutrality. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim gives the erasure-request no-null reasons from the unquoted table.
- **FAIL** The contested claim under budget trolley case is that surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — unsupported, not atomic
  - The quoted evidence gives only the lower-number-wins rule, while the claim combines the contested-claim lever and omitting-both consequence from the unquoted table.
- **FAIL** For a contested claim under budget, there is no null action because omitting both sides also removes the disagreement from view. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim gives the contested-claim no-null reason from the unquoted table.
- **FAIL** The retrieval noise (ε) trolley case is that accepting occasional retrieval failure is the lever, and determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported, not atomic
  - The quoted evidence gives only the lower-number-wins rule, while the claim combines the retrieval-noise lever and determinism consequence from the unquoted table.
- **FAIL** For retrieval noise (ε), there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim gives the retrieval-noise no-null reason from the unquoted table.
- **FAIL** In the Context Store, assembly is structurally a trolley problem. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim asserts assembly is structurally a trolley problem, stated in a later unquoted sentence.
- **FAIL** In the Context Store, assembly is structurally a trolley problem because every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — unsupported, not atomic, wrong kind (should be Definition)
  - The quoted evidence gives only the lower-number-wins rule, while the claim combines the assembly classification with the omission decision and Second Law purpose from later unquoted sentences.
- **FAIL** In the Context Store, every context is a decision about what to omit. — unsupported, wrong kind (should be Behaviour)
  - The quoted evidence gives only the lower-number-wins rule, while the claim asserts every context is a decision about what to omit, stated in a later unquoted sentence.
- **FAIL** In the Context Store, omission is the exact harm the Second Law exists to prevent. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim asserts omission is the harm the Second Law exists to prevent, stated in a later unquoted sentence.
- **FAIL** The laws of the Context Store are in tension with the operational reality of the system on every single request. — unsupported
  - The quoted evidence gives only the lower-number-wins rule, while the claim asserts the laws are in tension on every request, stated in a later unquoted sentence.
- **FAIL** Pretending the tension between the Context Store's laws and operational reality does not exist would make the laws decorative. — unsupported, wrong kind (should be Behaviour)
  - The quoted evidence gives only the lower-number-wins rule, while the claim asserts pretending otherwise would make the laws decorative, stated in a later unquoted sentence.
- **FAIL** Restraint-only ethics have nothing to say about the context store's trolley cases. — wrong kind (should be Status)
  - The evidence states restraint-only ethics have nothing to say there, and the claim resolves there as the context store's trolley cases without adding content beyond the section.
- **PASS** The 'do no harm' principle assumes that a null action exists.
  - The evidence states 'Do no harm' assumes a null action exists, exactly the definition the claim asserts.
- **PASS** In the context store, the trolley problem is the standing counterexample to the assumption that a null action exists.
  - The evidence calls the trolley problem the standing counterexample in the context of the null-action assumption, and the claim states that relation without adding a different target.
- **PASS** The context store has genuine trolley cases — not hypotheticals, but paths that execute on every request.
  - The evidence states the system has genuine trolley cases, not hypotheticals, executing on every request, exactly as claimed.
- **PASS** In the context budget trolley case, the lever is that including entry A means excluding entry B.
  - The table row gives including entry A means excluding entry B as the context-budget lever, exactly as claimed.
- **PASS** In the context budget trolley case, there is no null action because injecting nothing is also a choice, and usually the worse one.
  - The table row gives injecting nothing as also a choice and usually worse under the heading why there is no null action, exactly as claimed.
- **PASS** In the retention window trolley case, the lever is that pruning old reference events destroys the record.
  - The table row gives pruning old reference events destroying record as the retention-window lever, exactly as claimed.
- **PASS** In the retention window trolley case, there is no null action because unbounded growth makes the store unusable, which loses everything.
  - The table row gives unbounded growth making the store unusable and losing everything under the heading why there is no null action, exactly as claimed.
- **PASS** In the erasure request trolley case, the lever is that honouring an erasure request destroys the record.
  - The table row gives honouring an erasure request destroying the record as the lever, exactly as claimed.
- **PASS** In the erasure request trolley case, there is no null action because refusing an erasure request harms the person, and retaining by default is a decision, not neutrality.
  - The table row gives refusing harming the person and retaining by default being a decision, not neutrality, under the heading why there is no null action, exactly as claimed.
- **PASS** In the contested-claim-under-budget trolley case, the lever is that surfacing one side may be worse than surfacing neither.
  - The table row gives surfacing one side may be worse than surfacing neither as the contested-claim lever, exactly as claimed.
- **PASS** In the contested-claim-under-budget trolley case, there is no null action because omitting both sides also removes the disagreement from view.
  - The table row gives omitting both removing the disagreement from view under the heading why there is no null action, exactly as claimed.
- **PASS** In the retrieval-noise (ε) trolley case, the lever is accepting occasional retrieval failure.
  - The table row gives accepting occasional retrieval failure as the retrieval-noise lever, exactly as claimed.
- **PASS** In the retrieval-noise (ε) trolley case, there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10).
  - The table row gives determinism entrenching the ranking's own bias under the heading why there is no null action, exactly as claimed.
- **PASS** In the context store, assembly is structurally a trolley problem.
  - The evidence states assembly is structurally a trolley problem, exactly the classification the claim asserts.
- **FAIL** In the context store, every context is a decision about what to omit. — wrong kind (should be Behaviour)
  - The evidence states every context is a decision about what to omit, exactly as claimed, though the assertion describes assembly behaviour rather than a term definition.
- **FAIL** In the context store, omission is the exact harm the Second Law exists to prevent. — wrong kind (should be Purpose)
  - The evidence states omission is the exact harm the Second Law exists to prevent, so the claim states the Second Law's purpose rather than a term definition.
- **PASS** The context store's laws are in tension with the operational reality of the system on every single request.
  - The evidence states the laws are in tension with operational reality on every single request, exactly as claimed.
- **FAIL** If the tension between the context store's laws and operational reality were ignored, the laws would become decorative. — wrong kind (should be Behaviour)
  - The evidence states pretending otherwise would make them decorative, and the claim resolves otherwise and them from the preceding tension sentence without choosing between alternatives.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, the Design Principles should be applied with judgment.
  - The evidence says “Apply judgment” and the claim restates that instruction for the Continuum Engine Design Principles.
- **PASS** The Continuum Engine Design Principles describe why, and are meant to be used to reason about novel situations.
  - The evidence says the principles describe why and should be used to reason about novel situations, matching the claim's purpose statement.
- **PASS** In Continuum Engine, the 'Async all the way' principle forbids the use of `.Result`, `.Wait()`, and `Task.Run()`.
  - The evidence forbids .Result, .Wait(), and Task.Run(), and the claim asserts exactly those three prohibitions.
- **PASS** In Continuum Engine, every public method accepts and propagates a CancellationToken.
  - The evidence states every public method accepts and propagates CancellationToken, matching the claim.
- **PASS** In Continuum Engine, business logic must never be placed in endpoints.
  - The evidence says no business logic in endpoints, matching the claim's prohibition.
- **PASS** In Continuum Engine, the architectural layering is Endpoints → services → repos/clients.
  - The evidence gives the Endpoints to services to repos/clients layering, matching the claim's architectural description.
- **FAIL** In Continuum Engine, the boundary between endpoints, services, and repos/clients is strict. — wrong kind (should be Design)
  - The evidence states a strict boundary, supporting the claim, but strictness here describes the architecture rather than a separate must-action, so Design fits.
- **PASS** In Continuum Engine, multi-step logic in repo operations is unified into single SQL using CTEs or multi-table UPDATEs.
  - The evidence directs unifying multi-step logic into single SQL using CTE or multi-table UPDATE, matching the claim.
- **FAIL** In Continuum Engine, Postgres owns atomicity. — wrong kind (should be Design)
  - The evidence says to let Postgres own atomicity, supporting the claim, but it states a design responsibility rather than a named choice between alternatives, so Design fits.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The evidence says CAS return values are never discarded, matching the claim exactly.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence defines a false CAS return as meaning the precondition failed, matching the claim.
- **PASS** In Continuum Engine, when a CAS return value is false, the developer must throw or log.
  - The evidence follows the false-precondition explanation with “Throw or log”, supporting the claim's required response.
- **PASS** In Continuum Engine, failure paths get equal design attention to success paths.
  - The evidence says failure paths get equal design attention, supporting the claim's comparison with success paths.
- **PASS** In Continuum Engine, for every workflow phase, developers must consider what happens if the phase fails after the prior phase succeeded.
  - The evidence asks for every workflow phase what happens if it fails after the prior phase succeeded, matching the claim's required consideration.
- **PASS** In Continuum Engine, when a workflow phase fails, developers must determine whether the state is recoverable.
  - The evidence asks whether the state is recoverable after a phase failure, supporting the claim's required determination.
- **PASS** In Continuum Engine, tenant verification must be performed on every mutation.
  - The evidence states tenant verification on every mutation, matching the claim exactly.
- **PASS** In Continuum Engine, tenant verification is required on every mutation because each HTTP call is an independent trust boundary.
  - The evidence pairs tenant verification on every mutation with each HTTP call being an independent trust boundary, supporting the claim and its reason.
- **PASS** In Continuum Engine, a call must never rely on a prior call's tenant validation.
  - The evidence says never rely on a prior call's validation, matching the claim's prohibition on relying on prior tenant validation.
- **PASS** In Continuum Engine, Redis is the fast path.
  - The evidence calls Redis the fast path, matching the claim exactly.
- **PASS** In Continuum Engine, Postgres is truth.
  - The evidence calls Postgres truth, matching the claim exactly.
- **PASS** In Continuum Engine, the architecture must not be flipped to Postgres-first without being asked.
  - The evidence says do not flip to Postgres-first without being asked, matching the claim's prohibition.
- **PASS** In Continuum Engine, cached projections must be invalidated after a CAS operation when rowsAffected > 0.
  - The evidence requires invalidating cached projections after CAS when rowsAffected is greater than zero, matching the claim.
- **PASS** In Continuum Engine, cached projections are invalidated via SafeRemoveAsync.
  - The evidence says cached projections are invalidated via SafeRemoveAsync, matching the claim's narrower mechanism statement.
- **PASS** In Continuum Engine, cache invalidation is best-effort and must never block on cache failure.
  - The evidence describes cache invalidation as best-effort and says never block on cache failure, matching the claim.
- **PASS** In Continuum Engine, data should be streamed, not buffered.
  - The evidence says stream and don't buffer, matching the claim's direction.
- **PASS** In Continuum Engine, the gateway must not perform full-output serialization.
  - The evidence says no full-output serialization in the gateway, matching the claim's prohibition.
- **PASS** In Continuum Engine, the gateway streams data from Redis directly to the HTTP response.
  - The evidence says stream Redis to the HTTP response in the gateway context, matching the claim's flow description.
- **PASS** In Continuum Engine, buffers must be reused in hot loops.
  - The evidence says reuse buffers in hot loops, matching the claim exactly.
- **PASS** In Continuum Engine, one cancellation token is used; connect and iterate tokens must not be split.
  - The evidence says use one cancellation token and don't split connect versus iterate tokens, matching the claim.
- **PASS** In Continuum Engine, the [EnumeratorCancellation] attribute makes WithCancellation() additive.
  - The evidence says [EnumeratorCancellation] makes WithCancellation() additive, matching the claim exactly.
- **PASS** In Continuum Engine, existence checks on hot paths are folded into mutation SQL; no separate SELECT is used.
  - The evidence says fold existence checks into mutation SQL with no separate SELECT, matching the claim.
- **PASS** In Continuum Engine, JSONB deserialization and full-row loads must not occur on streaming paths.
  - The evidence prohibits JSONB deserialization or full-row loads on streaming paths, matching the claim.
- **PASS** In Continuum Engine, redundant failure handling must be avoided; before adding error handling at a higher layer, developers must verify the lower layer doesn't already handle it.
  - The evidence says no redundant failure handling and to verify the lower layer before adding higher-layer handling, matching the claim.
- **PASS** In Continuum Engine, after removing an enum variant, developers must search for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence lists string literals, comments, mirrored variants in other enums, and documentation to search after removing an enum variant, matching the claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **FAIL** Continuum Engine needs Docker Desktop and LM Studio running. — wrong kind (should be Design)
  - The evidence states that Continuum needs Docker Desktop and LM Studio running, and the claim repeats that dependency with the full Continuum Engine name, so it is sound as a dependency statement.
- **PASS** In Continuum Engine, Docker Desktop and LM Studio must never be shut down as part of a task.
  - The evidence says to make sure they are running and never shut either down as part of a task, and the claim states that prohibition for both Docker Desktop and LM Studio, so it is sound.
- **PASS** The one exception to not shutting down LM Studio in Continuum Engine is the VRAM-leak restart described in `docs/models/LOCAL_LLM.md`.
  - The evidence identifies LM Studio's one exception as the VRAM-leak restart in the named document, and the claim states that same exception to the shutdown prohibition, so it is sound.
- **PASS** In Continuum Engine, Docker must be started only with the command `docker desktop start`.
  - The evidence says to start Docker only with `docker desktop start`, and the claim restates that only-with restriction, so it is sound.
- **PASS** The command `docker desktop start` is idempotent.
  - In context the evidence's 'It is idempotent' refers to `docker desktop start`, and the claim attributes idempotence to that command, so it is sound.
- **PASS** In Continuum Engine, Docker must never be force-killed.
  - The evidence explicitly says never force-kill Docker, and the claim states only that prohibition, so it is sound.
- **PASS** In Continuum Engine, Docker's Reset to factory defaults must never be used, because it deletes the persistent volumes.
  - The evidence prohibits Reset to factory defaults and gives deleting persistent volumes as its effect, and the claim states both the prohibition and that reason, so it is sound.
- **PASS** Docker's Reset to factory defaults deletes the persistent volumes.
  - The evidence states that Reset to factory defaults deletes the persistent volumes, and the claim repeats only that effect, so it is sound.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, such as a background task or a tool call.
  - The evidence prohibits launching Docker from a process that may be killed, giving background task or tool call as examples, and the claim repeats that prohibition and examples, so it is sound.
- **PASS** When Docker is killed along with its parent process, Docker exits uncleanly and the socket files it leaves behind crash its next start.
  - The evidence states that Docker killed with its parent exits uncleanly and its socket files crash its next start, and the claim repeats both linked consequences, so it is sound.
- **PASS** In Continuum Engine, the AppHost's pre-launch starts Docker detached.
  - In context the evidence's 'starts it detached' refers to Docker, and the claim states that the AppHost's pre-launch starts Docker detached, so it is sound.
- **PASS** The AppHost's pre-launch starts Docker detached because Docker killed along with its parent exits uncleanly and the socket files it leaves crash its next start.
  - The evidence's 'for this reason' refers to the preceding unclean-exit and socket-file crash, and the claim states the detached start together with that reason, so it is sound.
- **PASS** In Continuum Engine, a destructive command's path must never be built from a value that could be empty.
  - The evidence prohibits building a destructive command's path from a value that could be empty, and the claim repeats that prohibition, so it is sound.
- **PASS** In Continuum Engine, before building a destructive command's path, the value must be asserted to be absolute and non-empty, and the path must be printed first.
  - The evidence requires asserting the value is absolute and non-empty and printing it first, and the claim restates those checks before building the path, so it is sound.
- **FAIL** In Continuum Engine, a shell's working directory is often the repository root. — wrong kind (should be Behaviour)
  - The evidence states a shell's working directory is often the repository root without a temporal marker, and the claim repeats that general shell behaviour, so it is sound as a behaviour statement rather than a status statement.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **FAIL** In Continuum Engine, the target framework is .NET 10 with C# 14.0. — wrong kind (should be Design)
  - The evidence states .NET 10 / C# 14.0 as the target, and the claim states only that target without adding a prohibition.
- **PASS** In Continuum Engine, code must not target older frameworks than .NET 10 / C# 14.0.
  - The evidence's 'Do not target older frameworks' directly supports the prohibition in the claim.
- **PASS** In Continuum Engine, the only data access libraries used are Dapper and Npgsql.
  - The evidence 'Dapper + Npgsql only' supports restricting data access libraries to those two.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - The evidence lists parameterized, co-located and never concatenated SQL, matching all parts of the claim.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script, not by adding a new script.
  - The evidence states schema and seed changes edit the original init script, implying the claimed edit-rather-than-add approach.
- **PASS** In Continuum Engine, schema changes are made by editing the CREATE statement in Continuum.PostgreSql/Scripts/00_init/.
  - The evidence directs changing the CREATE in Continuum.PostgreSql/Scripts/00_init/, matching the schema part of the claim.
- **PASS** In Continuum Engine, seed data changes are made by editing the row in Scripts/01_seed/.
  - The evidence directs changing the row in Scripts/01_seed/, matching the seed part of the claim.
- **PASS** In Continuum Engine, update scripts must never be added.
  - The evidence 'Never add an update script' directly supports the claim's prohibition.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script.
  - The evidence explains DbUp journaling by name preventing re-runs, describing how the mechanism works.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script, as described in Continuum.AppHost/README.md.
  - The evidence states to rebuild the dev database to apply an edited script and points to the AppHost README.
- **FAIL** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests. — wrong kind (should be Behaviour)
  - The evidence states the dev database data is disposable and dropped after extraction tests, describing its lifecycle rather than a today-marked status.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states the init scripts alone must always build the current database, matching the claim.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - The evidence states existing update scripts get folded in and deleted, matching the claim.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence states Temporal workflows are deterministic, which the claim restates as a constraint on workflows.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Activities, not in Temporal workflows themselves.
  - 'Non-determinism only inside Activities' supports restricting non-determinism to Activities and excluding workflows.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - The evidence states clients never see Redis keys, only Gateway URLs and attach tokens, matching the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence 'Gateways never call inference providers' directly supports the claim.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence 'Only Workers execute inference' directly supports the claim.
- **PASS** In Continuum Engine, Span-based overloads of CommunityToolkit are preferred.
  - The evidence says to prefer Span-based overloads, and the claim preserves that preference strength.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - The evidence states zero-copy with no intermediate byte arrays, matching the claim's implementation constraint.
- **PASS** In Continuum Engine, code must be benchmarked before assuming performance characteristics.
  - 'Benchmark before assuming' in the hot-path context supports benchmarking before assuming performance characteristics.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - The evidence requires a BenchmarkDotNet benchmark for hot-path or allocation-sensitive code, with streaming, per-token loops and batching as examples.
- **FAIL** In Continuum Engine, BenchmarkDotNet benchmarks are written in src/Core/Utilities/Continuum.Benchmarks, and older suites in src/Benchmarks/ move there as they are touched. — not atomic, wrong kind (should be Design)
  - The evidence gives both the new benchmark location and the migration of older suites, which are two separate assertions about where benchmarks live and where older suites will go.
- **PASS** In Continuum Engine benchmarks, [MemoryDiagnoser] and [ShortRunJob] are used to measure allocations empirically.
  - The evidence directs using [MemoryDiagnoser] and [ShortRunJob] to measure allocations empirically, matching the claim.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - The evidence states to commit the benchmark alongside the code so the decision is reproducible, matching the claim.
- **PASS** In Continuum Engine, numbers are evidence for performance decisions, not gut feel.
  - 'Gut feel is not evidence — numbers are' supports treating numbers, not gut feel, as evidence for performance decisions.
- **PASS** In Continuum Engine, a parameter must never be fitted on a metric that a weaker setting improves for free.
  - The evidence's 'Never fit a parameter on a metric that a weaker setting improves for free' directly supports the claim.
- **FAIL** In Continuum Engine, fitting on recall alone drives the retrieval threshold until the gate stops firing, because recall rises monotonically as the threshold falls, improving the headline number while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence describes recall rising as the threshold falls and fitting on recall alone driving the threshold until the gate stops firing, a mechanism description rather than a must-statement.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - The evidence directs fitting on a balanced objective of recall and correct abstention, matching the claim.
- **PASS** In Continuum Engine, where a mechanism has an invariant, it is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence directs applying an invariant as an admissibility filter over the parameter grid rather than judging cells by eye.
- **PASS** On 2026-09-21, the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units; as a judgement call it would have been judged wrong.
  - The evidence records rejection of the top-scoring configuration on 2026-09-21 for failing cold-start reachability by 0.08 units, a choice between configurations.
- **PASS** In Continuum Engine, the primary source must be read directly and not summarised.
  - 'Read the primary source, do not summarise it' supports requiring direct reading rather than summarised reading.
- **FAIL** In Continuum Engine, a search summary is not a citation. — wrong kind (should be Definition)
  - The evidence classifies a search summary as not a citation, defining what counts as a citation rather than stating a must.
- **FAIL** On 2026-09-21, four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after installing pdftotext -layout, the re-read overturned five claims, three about the codebase's own activation spec. — wrong kind (should be Status)
  - The evidence reports the dated historical episode of four sources worked from summaries and a re-read overturning five claims, without presenting a choice between alternatives.
- **PASS** In Continuum Engine, pdftotext is available and should be used; if a paper is not already in docs/research/, curl -sk should be used to fetch it.
  - The evidence states pdftotext is available to use and to curl -sk the paper if it is not already in docs/research/.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary with an explanation, so the recheck list already exists when access arrives.
  - The evidence directs marking an unreadable source's claim as secondary with a reason so a recheck list exists, a rule with its reason.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - The evidence's 'Never quote an example model's settings as an architecture default' directly supports the claim.
- **PASS** ACT-R tutorial models set :rt to −2, :ans to 0.4, and :lf to 0.63, but the architecture defaults are 0.0, nil, and 1.0 respectively.
  - The evidence gives ACT-R tutorial values :rt −2, :ans 0.4, :lf 0.63 and architecture defaults 0.0, nil, 1.0, defining the contrast.
- **FAIL** In Continuum Engine, multiple secondary sources repeat ACT-R tutorial numbers as canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - The evidence describes secondary sources repeating tutorial numbers as canonical and the error propagating into fitted constants, a description of what happens rather than a must-statement.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - The evidence states defaults come from the reference manual or source, never from a worked example, matching the claim.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence states an evaluation corpus may not contain documents describing the evaluation, matching the claim.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in docs/research/memory/ overstated recall by 8 points for an entire session. — wrong kind (should be Behaviour)
  - The evidence describes evaluation-describing documents scoring as gold and invisibly inflating results, with the docs/research/memory/ table overstating recall by 8 points, describing behaviour rather than a must-statement.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - The evidence states hand-maintained exclusion lists do not work because contaminating documents are written after the list, describing why they fail rather than stating a must.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence directs enforcing corpus exclusion in code by failing the run on an arm or probe identifier mention, matching the claim.

**Missed**
- BenchmarkDotNet benchmarks are to compare candidate approaches.
- When a mechanism has an invariant, cells should not be judged by eye (separate emphasis already partly covered, but the by-eye prohibition as distinct from the filter is not fully separated).
- Defaults must never come from a worked example is covered, but the specific source hierarchy — reference manual or source — is the only allowed origin and should be kept distinct from the general rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** The Relay uses two transports for ephemeral push notifications.
  - The evidence states there are two transports for ephemeral push notifications and the claim asserts exactly that for the Relay, with no added detail.
- **PASS** The Relay's Raw WebSocket transport uses ContinuumWebSocket<T> and is client-agnostic, supporting Go, Rust, and Python.
  - The evidence identifies Raw WebSocket as ContinuumWebSocket<T> and client-agnostic for Go, Rust, and Python, matching the claim's identification and client list.
- **PASS** The Relay's SignalR transport uses RelayHub and is convenient for .NET and JS clients via hub groups.
  - The evidence identifies SignalR as RelayHub convenient for .NET and JS via hub groups, matching the claim's transport, implementation, and use.
- **PASS** The Relay provides best-effort delivery for its notifications.
  - The evidence states Relay is best-effort and the claim restates that as best-effort delivery without adding a stronger guarantee or condition.
- **PASS** In the Relay, durability comes from Redis Streams for replay and Postgres for truth.
  - The evidence states durability comes from Redis Streams for replay and Postgres for truth, which the claim reproduces for the Relay.
- **PASS** In the Relay, clients are responsible for handling reconnection.
  - The evidence states clients handle reconnection and the claim restates that responsibility for clients in the Relay without adding a condition or reason.

**Missed**
- Both the Raw WebSocket and SignalR transports broadcast the same RelayEvent.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **PASS** In Continuum Engine, the single generic WebSocket wrapper lives in Continuum.Sockets.
  - The evidence states a single generic wrapper in Continuum.Sockets and the claim asserts exactly that location and singleness, so it is sound.
- **PASS** In Continuum Engine, ILogger<ContinuumWebSocket<T>> is always the first constructor parameter of ContinuumWebSocket<T>.
  - The evidence states ILogger<ContinuumWebSocket<T>> is always the first constructor parameter and the claim repeats that requirement for ContinuumWebSocket<T> without addition, so it is sound.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> uses WebSocketStream for all I/O.
  - The evidence directs using WebSocketStream for all I/O and the claim asserts ContinuumWebSocket<T> uses WebSocketStream for all I/O, so it is sound.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> never uses manual ArrayPool buffering.
  - The evidence states there is no manual ArrayPool buffering and the claim asserts ContinuumWebSocket<T> never uses manual ArrayPool buffering, so it is sound.
- **PASS** In Continuum Engine, the state properties of ContinuumWebSocket<T> (IsOpen, IsFaulted, NeedsReconnecting) are derived, not mutated.
  - The evidence states the state properties IsOpen, IsFaulted and NeedsReconnecting are derived, not mutated, and the claim asserts the same for those properties, so it is sound.
- **PASS** In Continuum Engine, the state properties of ContinuumWebSocket<T> are IsOpen, IsFaulted, and NeedsReconnecting.
  - The evidence lists IsOpen, IsFaulted and NeedsReconnecting as the state properties and the claim asserts only that list, so it is sound.
- **PASS** In Continuum Engine, the Closed property of ContinuumWebSocket<T> is defined as Task.WhenAny(_readTask, _writeTask).
  - The evidence gives Closed as Task.WhenAny(_readTask, _writeTask) and the claim asserts the same definition for ContinuumWebSocket<T>, so it is sound.
- **PASS** In Continuum Engine, ReconnectAsync(WebSocket) in ContinuumWebSocket<T> swaps the socket and restarts loops, preserving channel references.
  - The evidence states ReconnectAsync(WebSocket) swaps the socket and restarts loops while preserving channel references and the claim asserts all of that for ContinuumWebSocket<T>, so it is sound.
- **PASS** In Continuum Engine, ReconnectAsync(WebSocket) preserves channel references when swapping the socket and restarting loops.
  - The evidence states ReconnectAsync(WebSocket) preserves channel references when swapping the socket and restarting loops and the claim asserts that preservation, so it is sound.
- **PASS** In Continuum Engine, a client-side ContinuumWebSocket<T> requires an explicit connect; there is no auto-connect.
  - The evidence states client-side connection is explicit with no auto-connect and the claim asserts an explicit connect is required and there is no auto-connect, so it is sound.
- **PASS** In Continuum Engine, RelayDisconnectedException signals failure on the client side of ContinuumWebSocket<T>.
  - The evidence states on the client side RelayDisconnectedException signals failure and the claim asserts that same signalling for ContinuumWebSocket<T>, so it is sound.
- **PASS** In Continuum Engine, the server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct).
  - The evidence states server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct) and the claim asserts the same mechanism, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine, the debugging rule 'Decompose first, guess never' means that when something isn't working end-to-end, developers should not keep restarting the full system hoping for different output.
  - The evidence gives the rule name and the prohibition on restarting the full system when something is not working end-to-end, exactly as the claim restates it.
- **PASS** In Continuum Engine, when something isn't working end-to-end, a developer should write the smallest possible integration test that isolates the suspect layer.
  - The bullet gives the condition and the imperative to write the smallest possible integration test isolating the suspect layer, matching the claim.
- **PASS** In Continuum Engine debugging, a test that finds a bug in 2 seconds is always better than the 47th AppHost restart.
  - The evidence states verbatim that the 2-second test is always better than the 47th AppHost restart, and the claim preserves that comparison and certainty.
- **PASS** Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure.
  - The evidence states Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure, exactly as the claim asserts.
- **FAIL** In Continuum Engine debugging, the integration test harness exists to be used for writing focused tests against failing layers. — wrong kind (should be Purpose)
  - The evidence says the harness exists and to use it, while the claim reframes this as a purpose for writing focused tests against failing layers, so it asserts a purpose rather than a must-use rule.
- **PASS** In Continuum Engine, when debugging a specific failing layer, a developer should write a focused test against the specific layer that's failing.
  - The evidence gives the imperative to write a focused test against the specific failing layer, which the claim restates with its condition.
- **PASS** In Continuum Engine, the 'Strip the stack' debugging rule means that if the workflow isn't processing, developers should not debug through Console → API → Temporal → Worker.
  - The evidence gives the 'Strip the stack' rule and the prohibition on debugging through Console, API, Temporal and Worker when the workflow is not processing, as claimed.
- **PASS** In Continuum Engine, if the workflow isn't processing, a developer should connect a TemporalClient directly, start a workflow, signal it, and query it.
  - The bullet gives the workflow condition and the direct TemporalClient procedure of starting, signalling and querying a workflow, matching the claim as one procedure.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly works, the problem is upstream.
  - The evidence, read with the preceding direct TemporalClient sentence, supports the inference that success means the problem is upstream, as the claim states.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly doesn't work, the problem is in the workflow.
  - The evidence, read with the preceding direct TemporalClient sentence, supports the inference that failure means the problem is in the workflow, as the claim states.
- **PASS** In Continuum Engine, the 'Strip the stack' debugging rule advocates a binary search approach, not full-stack prayer.
  - The evidence states 'Binary search, not full-stack prayer', a choice of binary search over full-stack debugging, which the claim restates.

**Missed**
- After writing a focused test, run it, read the assertion failure, and fix the code.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine's Code Style, code follows existing patterns.
  - The evidence states 'Follow existing patterns' and the claim restates that same requirement for Continuum Engine's Code Style.
- **PASS** In Continuum Engine's Code Style, comments are written only when they explain non-obvious behavior.
  - The evidence says no comments unless they explain non-obvious behavior and the claim preserves that conditional restriction.
- **PASS** In Continuum Engine's Code Style, primary constructors are used where the codebase already does.
  - The evidence says to use primary constructors where the codebase does and the claim preserves that condition.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is used in `Core/` only.
  - The evidence places `ConfigureAwait(false)` in `Core/` only and the claim asserts exactly that scope restriction.
- **PASS** In Continuum Engine's Code Style, comments are simple, succinct, and written only when needed.
  - The evidence headings comments as simple, succinct, and only when needed and the claim restates all three qualities.
- **PASS** In Continuum Engine's Code Style, a comment is one line unless one line genuinely will not do.
  - The evidence states one line unless one line genuinely will not do and the claim preserves that exception.
- **PASS** In Continuum Engine's Code Style, a `<summary>` is usually enough for a comment.
  - The evidence says a `<summary>` is usually enough and the claim preserves the qualifier usually.
- **PASS** In Continuum Engine's Code Style, `<remarks>` is used only for a trap that will cost someone an afternoon.
  - The evidence limits `<remarks>` to a trap that will cost someone an afternoon and the claim preserves that sole condition.
- **PASS** In Continuum Engine's Code Style, comments never include history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence prohibits history in code and lists the same examples and the claim restates that prohibition.
- **PASS** In Continuum Engine, tracking history is git's job and the journal's job, not the code's.
  - The preceding no-history rule makes 'That' refer to history, and the claim restates that history belongs to git and the journal rather than code.
- **PASS** In Continuum Engine's Code Style, comments never include rationale essays such as restating the design doc, re-arguing a decision, or explaining what a rename touched.
  - The evidence prohibits rationale essays and lists restating the design doc, re-arguing a decision, and explaining a rename and the claim preserves those prohibitions.
- **PASS** In Continuum Engine's Code Style, if the reader needs the design doc, the comment links the doc.
  - The evidence says to link the doc if the reader needs it and the claim preserves that conditional instruction.
- **PASS** In Continuum Engine's Code Style, comments describe the trap, not the code; if the line reads plainly, the comment says nothing.
  - The evidence says to comment the trap rather than the code and to say nothing when the line reads plainly and the claim preserves both parts of that single guidance.
- **PASS** In Continuum Engine's Code Style, a comment like `// Redis is the fast path` above a Redis call is considered noise.
  - The evidence calls the Redis fast-path comment above a Redis call noise and the claim restates that classification.
- **PASS** In Continuum Engine's Code Style, eight lines of doc comment on a `const string` is always wrong; comment length must earn itself.
  - The evidence gives both the general length principle and the eight-line `const string` prohibition and the claim preserves both without strengthening them.
- **PASS** In Continuum Engine's Code Style, if a comment is longer than the thing it describes, the comment is cut or moved to a doc.
  - The evidence says to cut a comment longer than the thing it describes or move it to a doc and the claim preserves those alternatives.
- **PASS** In Continuum Engine's Code Style, braces are always used and never omitted.
  - The evidence says always use braces and never omit them and the claim preserves that absolute requirement.
- **PASS** In Continuum Engine's Code Style, a single-line if statement is formatted as `if (condition) { statement; }`.
  - The evidence gives the single-line form `if (condition) { statement; }` and the claim restates that format.
- **PASS** In Continuum Engine's Code Style, braces in multi-line statements are placed on separate lines.
  - The evidence places multi-line braces on separate lines and the claim restates that placement rule.
- **PASS** In Continuum Engine's Code Style, `ILogger<T>` is always the first constructor/method parameter.
  - The evidence says `ILogger<T>` is always the first constructor or method parameter and the claim preserves that position requirement.
- **PASS** In Continuum Engine's Code Style, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The evidence places `private static readonly string` SQL fields directly above the first method that uses them and the claim preserves that placement.
- **PASS** In Continuum Engine's Code Style, INSERT/UPDATE statements use one column per line for clean diffs.
  - The evidence requires one column per line in INSERT or UPDATE for clean diffs and the claim preserves both the format and its reason.
- **PASS** In Continuum Engine's Code Style, explicit anonymous types are used for Dapper binding, and records/DTOs are never passed directly.
  - The evidence requires explicit anonymous types for Dapper binding and prohibits passing records or DTOs directly and the claim preserves both sides of that rule.
- **PASS** In Continuum Engine's Code Style, JSONB constructor parameters are named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence names JSONB constructor parameters `{Property}Json` of type `string?` for Dapper mapping and the claim preserves that naming and type.
- **PASS** In Continuum Engine's Code Style, computed typed JSONB properties deserialize once at construction.
  - The evidence says computed typed properties deserialize once at construction and the claim restates that construction-time behavior.
- **PASS** In Continuum Engine's Code Style, JSONB columns are aliased in SQL with the pattern `metadata AS MetadataJson`.
  - The evidence gives the SQL alias example `metadata AS MetadataJson` and the claim restates that JSONB alias pattern.
- **PASS** In Continuum Engine's Code Style, JSONB writes bind back to the column name.
  - The evidence says writes bind back to column name and the claim restates that JSONB write binding rule.
- **PASS** In Continuum Engine's Code Style, the repository never touches `System.Text.Json`.
  - The evidence says the repo never touches `System.Text.Json` and the claim preserves that absolute prohibition.
- **PASS** In Continuum Engine's Code Style, cache code is extracted into reusable `static` helpers with `<T>`.
  - The evidence says to extract cache code into reusable `static` helpers with `<T>` and the claim preserves that extraction rule.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a read failure returns null.
  - The evidence lists null on read failure as part of best-effort cache handling and the claim isolates that read-failure behavior.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a write failure is swallowed.
  - The evidence lists swallowing a write failure as part of best-effort cache handling and the claim isolates that write-failure behavior.
- **PASS** In Continuum Engine's Code Style, cache handling logs warnings on failures.
  - The evidence lists logging warnings as part of best-effort cache handling and the claim preserves that warning behavior for failures.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) for its testing.
  - The evidence states xUnit v3 with ValueTask-based IAsyncLifetime and the claim restates that framework choice without addition, so it is sound.
- **PASS** In Continuum Engine, collection-scoped fixtures are shared via ICollectionFixture<T>.
  - The evidence states collection-scoped fixtures use ICollectionFixture<T> and the claim restates that sharing mechanism, so it is sound.
- **PASS** In Continuum Engine, t.Run() compound tests are forbidden.
  - The evidence says no t.Run() compound tests and the claim expresses that prohibition as forbidden, so it is sound.
- **PASS** In Continuum Engine, unit tests live with their project.
  - The evidence states unit tests live with their project and the claim restates that placement, so it is sound.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder.
  - The evidence states a Continuum.Foo project gets a sibling Continuum.Foo.Tests in the same folder and the claim restates it, so it is sound.
- **PASS** In Continuum Engine, a unit test project's reference graph must be kept as narrow as the project it covers.
  - The evidence says to keep the test assembly reference graph as narrow as its covered project and the claim restates that requirement, so it is sound.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - The evidence classifies a test project pulling in half the solution as no longer a unit test, which defines the boundary of that term rather than stating a must, so the kind is wrong while the wording is sound.
- **PASS** Continuum Engine keeps unit test reference graphs narrow because consolidating unit tests caused assembly overreach, where one test project transitively referenced everything and a change anywhere rebuilt and re-ran the lot.
  - The evidence presents the narrow per-project approach as deliberate in response to consolidation causing assembly overreach and the claim restates that choice and reason, so it is sound.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, located at src/Aspire/.
  - The evidence states integration tests live in Continuum.Integration.Tests at src/Aspire and the claim restates both the project and location, so it is sound.
- **PASS** Continuum.Integration.Tests has one project, one PlatformFixture, and one Aspire platform boot, so containers start once rather than once per assembly.
  - The evidence states one project, one PlatformFixture, and one Aspire platform boot so containers start once rather than once per assembly and the claim restates that consolidated design, so it is sound.
- **PASS** Continuum.Integration.Tests uses one PlatformFixture and one Aspire platform boot so that containers start once rather than once per assembly.
  - The evidence gives the single fixture and boot arrangement with the purpose that containers start once rather than once per assembly and the claim restates that purpose, so it is sound.
- **PASS** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")].
  - The evidence says to share the PlatformFixture via Collection Platform and the claim resolves that reference and restates the sharing mechanism, so it is sound.
- **FAIL** Continuum.Integration.Tests requires Docker. — wrong kind (should be Design)
  - The evidence states Continuum.Integration.Tests requires Docker, which is a dependency on its runtime rather than a must-never prohibition, so the kind is wrong while the wording is sound.
- **PASS** Continuum.Integration.Tests has a folder structure of Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, and Services/.
  - The evidence lists the Infrastructure, Repos, Clients, and Services folders with the Infrastructure contents and the claim restates that structure, so it is sound.
- **PASS** In Continuum.Integration.Tests, the Infrastructure/ folder contains fixtures, credentials, and null doubles.
  - The evidence lists fixtures, credentials, and null doubles under Infrastructure and the claim restates those contents for that folder, so it is sound.
- **PASS** In Continuum Engine, the dividing line between unit tests and integration tests is Docker, not layer.
  - The evidence states the dividing line is Docker, not layer, which chooses Docker over layer as the criterion, so the claim is sound.
- **PASS** In Continuum Engine, a test that needs a live container is an integration test and belongs in the consolidated project (Continuum.Integration.Tests).
  - The evidence states a test needing a live container is an integration test belonging in the consolidated project and the claim identifies that project as Continuum.Integration.Tests from the preceding placement statement, so it is sound.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - The evidence states a test running on NSubstitute mocks alone belongs next to its project and the claim restates that placement, so it is sound.
- **PASS** Continuum.Models.Tests is the exception: it holds every model test, unit and integration, because all model code is one project.
  - The evidence presents Continuum.Models.Tests as the exception holding every model test because all model code is one project and the claim restates that consolidating choice and reason, so it is sound.
- **PASS** Continuum.Models.Tests store tests need only Postgres, so they run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection.
  - The evidence states the store tests need only Postgres and run on the shared PostgresFixture from Continuum.Aspire.Testing in their own ModelStore collection and the claim restates that design, so it is sound.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence states a test driving hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests and the claim restates that placement with the still qualifier, so it is sound.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - The evidence states a test that needs a model loads nothing itself and the claim restates that prohibition with its LOCAL_LLM U13 reference, so it is sound.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded and calls Assert.Skip naming the profile to load when the model isn't loaded.
  - The evidence states such a test checks the model is loaded and calls Assert.Skip naming the profile when it is not and the claim restates that behaviour, so it is sound.
- **FAIL** In Continuum Engine, a model-needing test must skip when the model isn't loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Rule)
  - The evidence gives a required skip when the model is not loaded together with the LM Studio reason that a missing model would otherwise pass silently, which is a rule with its reason rather than a purpose statement, so the kind is wrong while the wording is sound.

