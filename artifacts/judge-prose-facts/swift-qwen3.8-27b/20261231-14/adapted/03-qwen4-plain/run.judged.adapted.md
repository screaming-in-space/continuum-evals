# Judgement — 1

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The evidence defines Asimov's laws as action-directing and says a robot must act to prevent harm, which is exactly what the claim states.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it, which is exactly what a memory store must not become.
  - The evidence says the action-directing framing invites a system that decides and acts for you, and that a memory store must not become that.
- **PASS** The Hippocratic model fits the Context Store's laws better than Asimov's laws.
  - The evidence says the Hippocratic model fits better, and the surrounding section sets up the comparison with Asimov's laws.
- **PASS** Primum non nocere is a restraint.
  - The evidence directly states that Primum non nocere is a restraint.
- **PASS** The four laws of the Context Store are restraints, just as primum non nocere is a restraint.
  - The evidence says Primum non nocere is a restraint and that restraint is what the four laws are, so the claim is supported.
- **FAIL** None of the four laws of the Context Store tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - The evidence says none of the laws tells the store to pursue truth, promote good claims, or suppress bad ones.
- **PASS** Every one of the four laws of the Context Store is a prohibition.
  - The evidence says every one is a prohibition, and the surrounding context identifies that as the four laws.
- **PASS** The four laws of the Context Store express a single obligation: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The evidence gives the quoted obligation, and the section says the four laws are that single obligation.
- **FAIL** The Context Store must not be destroyed. — unsupported, unfaithful
  - The evidence says 'Do not destroy it,' but the section's referent is information being lost, not the Context Store itself.
- **PASS** The Context Store must not make information unreachable.
  - The evidence says 'Do not make it unreachable,' and the section frames the laws as obligations about information.
- **PASS** The Context Store must not let information go unchallengeable.
  - The evidence says 'Do not let it go unchallengeable,' and the surrounding text makes the referent information.
- **PASS** The Context Store must not obscure where information came from.
  - The evidence says 'Do not obscure where it came from,' and the section frames this as an obligation about information's origin.
- **PASS** The four laws of the Context Store address the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - The evidence says the four laws apply to the four ways information gets lost and lists deletion, burial, silencing, and laundering.
- **PASS** A store that only ever refrains is one that can be corrected.
  - The evidence directly states that a store that only ever refrains is one that can be corrected.
- **PASS** A store that acts on its own judgement of what is true is one that has to be right.
  - The evidence directly states that a store that acts on its own judgement of truth is one that has to be right.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence says an earlier draft said 'first, lose nothing,' and the section identifies that draft as the Context Store laws.
- **FAIL** The earlier draft's principle "first, lose nothing" was abandoned because it is unachievable, and unachievable principles get quietly abandoned — the failure mode described under "The honest problem with spirit clauses." — unsupported, unfaithful
  - The evidence says the principle is unachievable and that unachievable principles get quietly abandoned, but it does not state that this earlier draft was abandoned.
- **PASS** The Context Store loses things constantly and by necessity.
  - The evidence says this system loses things constantly and by necessity, and the surrounding context identifies this system as the Context Store.
- **PASS** The Context Store loses information through context budgets forcing omission, retention windows pruning events, and erasure requests destroying rows.
  - The evidence lists context budgets, retention windows, and erasure requests as the ways the system loses things.
- **PASS** A principle that context budgets, retention windows, and erasure requests all violate is a principle nobody can act on.
  - The evidence says a principle that those all violate is a principle nobody can act on, and 'those' are the listed loss mechanisms.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence directly states that Primum non nocere is not a prohibition on harm.
- **FAIL** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm. — wrong kind (should be Definition)
  - The evidence says surgeons cut people open, and the section uses that as an example showing that Primum non nocere is not a prohibition on harm.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence directly defines Primum non nocere as a priority ordering against intervention, not a ban.
- **PASS** The four laws of the Context Store should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence says the four laws should be read as strong prohibitions with a defined resolution when they collide.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - The evidence says 'do no harm' gives no guidance when every option harms and there is no null action.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The evidence says this system has trolley cases, and the prior sentence defines those as situations where every option harms and there is no null action.

**Missed**
- The laws say do not destroy information.
- The earlier draft's principle 'first, lose nothing' is unachievable.
- Unachievable principles are the ones that get quietly abandoned, which is the failure mode described under The honest problem with spirit clauses.
- The section points to Precedence for the trolley cases.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **PASS** Law Zero of the Context Store states: do not misrepresent what you hold.
  - The evidence is the bolded Law Zero command, and the claim states that command for Law Zero.
- **PASS** Law Zero was stated as "be truthful" in an earlier draft of the Context Store laws.
  - The evidence says the law was stated as "be truthful" in an earlier draft, which supports the historical wording.
- **PASS** The earlier "be truthful" version of Law Zero was unusable.
  - The evidence directly says that version was unusable, and the claim omits only the reason.
- **FAIL** Four mechanical prohibitions are not enough for the Context Store, because rules govern only the cases they reach. — wrong kind (should be Design)
  - The evidence gives the insufficiency and its reason, but the statement is an explanatory design point rather than a normative rule.
- **PASS** Everything beyond the rules in the Context Store is discretion, and discretion is where a system is actually shaped.
  - The evidence defines the residual "everything else" as discretion and says discretion is where systems are shaped.
- **PASS** A Context Store can satisfy all four laws and still be dishonest.
  - The evidence explicitly says a store can satisfy all four laws and still be dishonest.
- **FAIL** A Context Store can satisfy the "nothing deleted" letter of the Context Store laws but violate the spirit by ordering results so the inconvenient thing is never seen. — unsupported, unfaithful
  - The table supports a letter-satisfied/spirit-violated ordering example, but the claim adds "results," which the evidence does not state.
- **FAIL** A Context Store can satisfy the "everything reachable" letter of the Context Store laws but violate the spirit by making something reachable only by a path so obscure nobody walks it. — unsupported, unfaithful
  - The table supports an obscure path example, but the claim adds "only," which strengthens the path condition beyond the evidence.
- **PASS** A Context Store can satisfy the "contradiction surfaced" letter of the Context Store laws but violate the spirit by surfacing a contradiction with one side framed as fringe.
  - The table row directly supports framing one side as fringe while satisfying the contradiction-surfaced letter.
- **PASS** A Context Store can satisfy the "full provenance provided" letter of the Context Store laws but violate the spirit by providing provenance in a form nobody can read.
  - The table row directly supports providing provenance in an unreadable form while satisfying the full-provenance letter.
- **PASS** Satisfying the letter of the Context Store laws while violating the spirit is called malicious compliance.
  - The sentence labels the described letter/spirit violation as malicious compliance.
- **PASS** A rules-only system invites malicious compliance.
  - The sentence explicitly says a rules-only system invites malicious compliance.
- **PASS** Law Zero of the Context Store forbids malicious compliance.
  - The final sentence says Law Zero forbids the just-described malicious compliance.

**Missed**
- Law Zero is the spirit law of the Context Store.
- The reason the earlier 'be truthful' version of Law Zero was unusable is the difficulty with spirit clauses.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** Principles like "Be truthful" and "Do no evil" are unusable as written not because they are vague but because they are levers whose force depends on who defines the words. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted evidence says these principles are unusable because they are levers, but it does not state that their force depends on who defines the words.
- **FAIL** The force of principles like "Be truthful" depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — not atomic
  - The quoted evidence gives both the dependence on word-definition and the comparative cost of redefining a word versus changing code.
- **PASS** A spirit clause launders whatever the current definition happens to be, making compliance unfalsifiable the moment the definition is controlled by the party being audited.
  - The quoted evidence states that a spirit clause launders the current definition and makes a compliance statement unfalsifiable when the audited party controls the definition.
- **FAIL** "Don't be evil" failed not when it was removed but for years before that, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The quoted evidence states exactly that “Don't be evil” failed before removal while it meant whatever its author said it meant.
- **PASS** When a definition closes on itself — good is what we do, and we do good — the principle is not merely weak but actively providing cover.
  - The quoted evidence states that a self-closing definition makes a principle actively provide cover, not merely weak.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Definition)
  - The quoted evidence says Law Zero is deliberately not a claim about truth or goodness.
- **PASS** Law Zero is a correspondence property: it asks whether what the system shows matches what the system holds.
  - The quoted evidence defines the subject as a correspondence property asking whether what the system shows matches what it holds.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides — what the system shows and what the system holds — are inspectable.
  - The quoted evidence says the correspondence property is harder to redefine because both sides are inspectable, and the sides are the system's shown and held contents.
- **PASS** In the Context Store, if the store holds a claim with one corroborating author and thin activation and the interface presents it as settled, that is a misrepresentation regardless of whether the claim is true or whether anyone agrees on what "truth" means.
  - The quoted evidence gives the exact misrepresentation condition and says it does not depend on the claim's truth or shared agreement about truth.
- **PASS** Under Law Zero, nobody has to adjudicate the world to adjudicate the mismatch between what the system shows and what the system holds.
  - The quoted evidence says nobody has to adjudicate the world to adjudicate the mismatch, and the mismatch is between what the system shows and holds.
- **FAIL** Law Zero's narrowing costs reach and buys teeth. — wrong kind (should be Design)
  - The quoted evidence states that the narrowing costs reach and buys teeth.
- **FAIL** Law Zero says nothing about whether the store's contents are good. — wrong kind (should be Definition)
  - The quoted evidence says Law Zero says nothing about whether the store's contents are good.
- **FAIL** Law Zero says only that the store may not lie about itself. — wrong kind (should be Definition)
  - The quoted evidence says Law Zero says only that the store may not lie about itself.
- **PASS** The Context Store must never present a thin retrieval as a confident one.
  - The quoted imperative “Do not present a thin retrieval as a confident one” states the required prohibition.
- **PASS** The Context Store must never smooth away uncertainty because the interface looks better without it.
  - The quoted imperative “Do not smooth away uncertainty because the interface looks better without it” states the required prohibition and its reason.
- **PASS** The Context Store should say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The quoted imperative says to say “I do not recall anything relevant” rather than filling with the least-irrelevant thing to hand.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The quoted evidence states the behavioral consequence that a system unable to express ignorance will confabulate.
- **PASS** The Context Store must show the reasoning when asked, including when the reasoning is unflattering.
  - The quoted imperative says to show reasoning when asked, including when it is unflattering.
- **PASS** The Context Store must never imply more corroboration, more authority, or more currency than the record supports.
  - The quoted imperative says not to imply more corroboration, authority, or currency than the record supports.
- **FAIL** Under Law Zero, a store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The quoted evidence states that a store can be wrong about the world and still be truthful.
- **FAIL** Under Law Zero, a store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The quoted evidence states that a store cannot be truthful while misrepresenting what it holds.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **FAIL** The Third Law as first drafted covered only contradiction, and that was not enough because it failed to distinguish between consensus and unexamined claims. — unsupported, unfaithful
  - The quoted sentence says the first draft covered only contradiction and was insufficient, but it does not state the claimed reason that it failed to distinguish consensus from unexamined claims.
- **PASS** In the Context Store, a consensus claim is one from several independent authors, grounded in sources, and exercised in use.
  - The quoted bullet defines consensus as several independent authors, grounded in sources, and exercised in use, and the claim names that Context Store term.
- **PASS** In the Context Store, an unexamined claim is one that one person said once and nobody ever checked.
  - The quoted bullet defines unexamined as one person saying it once and nobody ever checking it, which is exactly what the claim asserts.
- **FAIL** Consensus and unexamined claims are opposite epistemic situations that are indistinguishable if the only thing surfaced is conflict. — wrong kind (should be Definition)
  - The quoted sentence says the two cases are opposite epistemic situations and indistinguishable when only conflict is surfaced, and the claim names those two cases.
- **PASS** A Context Store that only flags disagreement confuses absence of evidence with evidence of absence, reliably presenting an unexamined claim as if it were a consensus.
  - The quoted sentence says a store that only flags disagreement reliably presents the second case as the first, and the preceding list makes that mean unexamined as consensus.
- **PASS** R7 requires that concreteness is reported, not assumed.
  - The quoted heading states R7 as concreteness being reported rather than assumed, which is the rule the claim asserts.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, never exercised.
  - The quoted sentence says every result carries the listed deficits, and the claim restates that list under R7.
- **PASS** Under R7, the deficits on a result are meant to serve as disclosure, not as a score to be optimised.
  - The quoted fragment gives the disclosure-not-score contrast, and the immediately preceding sentence in the section ties that contrast to the deficits carried by every result.
- **FAIL** R7 is not an additional feature bolted onto Law Zero; it is Law Zero itself. — wrong kind (should be Definition)
  - The quoted sentence says R7 is not an added feature but is Law Zero, which is an identity claim about what R7 is rather than a recorded choice between alternatives.
- **PASS** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit of the store forbids.
  - The quoted sentence says presenting a thin unexamined claim with the same confidence as a corroborated one misrepresents the store and is the one thing the spirit forbids, with “of the store” only making the subject standalone.
- **PASS** Covering contradiction alone was an under-implementation of a rule already stated in the Context Store.
  - The quoted sentence says covering contradiction alone was an under-implementation of an already stated rule, and the section context identifies that as the Context Store rule.

**Missed**
- An uncontested claim may be either consensus or unexamined.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > The system flags; it never fabricates

- **PASS** In the Context Store, a concreteness deficit is never repaired automatically.
  - The evidence directly states the same never-automatic-repair rule for a concreteness deficit.
- **PASS** The Context Store never sharpens a vague claim, invents a citation, or infers an expiry to repair a concreteness deficit.
  - The evidence lists exactly the three prohibited acts in the concreteness-deficit context, and the claim only ties them to repairing such a deficit.
- **FAIL** The Context Store never sharpens, invents, or infers to repair a concreteness deficit because doing so would manufacture the specificity it is supposed to be reporting the absence of, which is a worse failure than the vagueness. — not standalone
  - The evidence gives the prohibition and the worse-failure reason, but the claim uses the pronoun phrase “doing so”, making it depend on prior reference.
- **PASS** In the Context Store, concreteness deficits accumulate into a work queue.
  - The evidence directly says deficits accumulate into a work queue.
- **FAIL** In the Context Store, resolving concreteness deficits is the neuromancer's job, and it is the neuromancer's main job. — wrong kind (should be Design)
  - The evidence assigns resolving deficits to the neuromancer and calls that responsibility the main one, which the claim paraphrases as the neuromancer’s main job.
- **PASS** In the Context Store, concreteness deficits are resolved by grounding, corroborating, bounding the currency, or superseding outright.
  - The evidence identifies grounding, corroborating, bounding currency, and superseding as the ways resolving deficits happens, and the claim states those ways without adding the agent.

**Missed**
- The system flags deficits; it never fabricates.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** The Fourth Law of the Context Store requires that every claim carries immutable provenance.
  - The evidence states as the law that every claim carries immutable provenance, which is exactly the asserted requirement.
- **PASS** The Fourth Law of the Context Store requires that every retrieval decision is explainable.
  - The evidence states as the law that every retrieval decision is explainable, matching the asserted requirement.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The evidence resolves “this” to the prior provenance and explainability requirements and says they are needed to audit the first three laws, which the claim states as their purpose.
- **PASS** In the Context Store, the context_lineage table records who, where, how and when, and is append-only.
  - The row says context_lineage records who, where, how and when and is append-only, with the SQL file identifying its definition.
- **PASS** The Fourth Law of the Context Store is enforced by context_lineage recording who, where, how and when in an append-only fashion, defined in 012_create-context-lineage.sql.
  - The table row under “Enforced by” identifies context_lineage’s append-only recording and its SQL definition as enforcement of the law.
- **PASS** The Fourth Law of the Context Store allows no anonymous path: every write produces a lineage row.
  - The row states no anonymous path and that every write produces a lineage row, which the claim expresses as a rule of the Fourth Law.
- **PASS** In the Context Store, the no-anonymous-path rule is enforced by ReplaceSourceAsync and CreateLineageAsync.
  - The row lists ReplaceSourceAsync and CreateLineageAsync as the enforcement locations for the no-anonymous-path requirement.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The row states ActivationTrace returns the full decomposition for every candidate scored.
- **PASS** The Fourth Law's requirement for explainable retrieval decisions is enforced by ActivationTrace returning the full decomposition for every candidate scored, as documented in 04_ACTIVATION.
  - The table row, under the Fourth Law enforcement header, ties ActivationTrace’s full decomposition and its 04_ACTIVATION documentation to explainable retrieval decisions.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The row states that non-retrieval reasons are answerable, not just retrieval reasons.
- **PASS** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded are used to explain why something was not retrieved.
  - The row lists ActivationTrace.Retrieved and ValidityExcluded as where the answerability of non-retrieval is enforced.

**Missed**
- The Fourth Law of the Context Store is named Accountability.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the Context Store's enforcement hierarchy, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence states exactly that an unviolatable law is stronger than a merely prohibited one, and the section context places this in the Context Store's enforcement hierarchy.
- **PASS** In the Context Store, each law should be pushed as far up the enforcement list as the law will go.
  - The evidence gives the same directive to move laws up the enforcement list as far as possible, so the claim adds no new assertion.
- **PASS** Tier 1 (Impossible) of the Context Store's enforcement tiers uses types and absent API surface as its mechanism.
  - The quoted table row assigns types and absent API surface as the mechanism for Tier 1.
- **PASS** Tier 1 (Impossible) of the Context Store's enforcement tiers covers most of the First and Fourth Laws.
  - The quoted table row states that Tier 1 covers most of the First and Fourth Laws.
- **PASS** Tier 2 (Detected) of the Context Store's enforcement tiers uses Roslyn analyzers as its mechanism.
  - The quoted table row assigns Roslyn analyzers as the mechanism for Tier 2.
- **PASS** Tier 2 (Detected) of the Context Store's enforcement tiers covers what the type system cannot express.
  - The quoted table row states that Tier 2 covers what the type system cannot express.
- **PASS** Tier 3 (Reviewed) of the Context Store's enforcement tiers uses the Law Zero test, answered in writing, as its mechanism.
  - The quoted table row assigns the Law Zero test, answered in writing, as the mechanism for Tier 3.
- **PASS** Tier 3 (Reviewed) of the Context Store's enforcement tiers covers judgement calls in the gaps.
  - The quoted table row states that Tier 3 covers judgement calls in the gaps.
- **PASS** Tier 4 (Visible) of the Context Store's enforcement tiers uses the record itself as its mechanism.
  - The quoted table row assigns the record itself as the mechanism for Tier 4.
- **PASS** Tier 4 (Visible) of the Context Store's enforcement tiers covers everything, after the fact.
  - The quoted table row states that Tier 4 covers everything, after the fact.

**Missed**
- The Context Store's enforcement is organized into four tiers, strongest first.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** The name "ethics linter" is the wrong name for the Tier 2 tool because it implies the tool encodes morality, which would give whoever controls that encoding authority over what counts as moral. — unsupported, unfaithful
  - The quoted evidence only says the name is wrong, while the claim adds the Tier 2 subject and the moral-encoding reason.
- **FAIL** If the Tier 2 tool claims to encode morality, whoever controls that encoding controls what counts as moral, turning the redefinition attack into a shipped NuGet package with the authority of a build error. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quote gives the conditional consequence for a tool generally, but the claim narrows it to the Tier 2 tool without that specificity in the evidence.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The quote directly defines a linter as not determining correctness but detecting defect-preceding patterns, and the claim says exactly that.
- **FAIL** The linter approach is better suited for Tier 2 because a linter does not determine correctness but detects patterns known to precede defects, which is a more appropriate epistemic posture. — unsupported, unfaithful
  - The quote supports that a linter is better suited and states its detection behavior, but it does not mention Tier 2 or the epistemic-posture justification.
- **PASS** A linter's pattern detection is heuristic, false-positive-prone, and suppressible.
  - The quoted adjectives describe the linter's detection behavior, and the claim states those same properties without adding new content.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The quote states that a linter never says the code is good and only says something smells, which is exactly what the claim asserts.
- **FAIL** The linter's epistemic posture of never saying code is good and only flagging that something smells is the right posture for the Tier 2 tool. — unsupported, unfaithful
  - The quote only says that an unstated posture is right here, so it does not specify the posture or the Tier 2 tool named in the claim.
- **FAIL** Continuum.Analyzers checks Law violations rather than virtue. — wrong kind (should be Behaviour)
  - The quote says Continuum.Analyzers checks Law violations rather than virtue, and the claim states that directly.
- **PASS** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, enforcing Law First.
  - The table row maps CTX0001 to detecting a DELETE outside the cascade and associates it with Law First, so the claim is supported and faithful.
- **PASS** Diagnostic CTX0002 detects an UPDATE against the context_lineage table, which is append-only, enforcing Law First.
  - The table row maps CTX0002 to detecting an UPDATE against context_lineage, notes the table is append-only, and associates it with Law First.
- **PASS** The context_lineage table is append-only.
  - The quoted table row explicitly says the context_lineage table is append-only, which is exactly the claim.
- **PASS** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, enforcing Law First.
  - The table row maps CTX0003 to detecting decayed or computed activation values written to a column and associates it with Law First.
- **PASS** Diagnostic CTX0004 detects activation computed without a floor term, enforcing Law Second.
  - The table row maps CTX0004 to detecting activation computed without a floor term and associates it with Law Second.
- **PASS** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern, enforcing Law Second.
  - The table row maps CTX0005 to detecting candidate filtering before scoring as the cascade anti-pattern and associates it with Law Second.
- **PASS** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, enforcing Law Third and Law Zero.
  - The table row maps CTX0006 to detecting a RecallResult consumed for .Included alone with disclosure fields discarded and associates it with Third / Zero.
- **PASS** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, enforcing Law Third.
  - The table row maps CTX0007 to detecting rendering an entry without its ConcretenessDeficit flags and associates it with Law Third.
- **PASS** Diagnostic CTX0008 detects a write path producing no lineage row, enforcing Law Fourth.
  - The table row maps CTX0008 to detecting a write path producing no lineage row and associates it with Law Fourth.
- **PASS** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically, because the disclosure existing does nothing if every caller drops it on the floor.
  - The quote says CTX0006 is closest to catching a Law Zero violation mechanically and gives the stated reason, so the claim is supported and faithful.
- **FAIL** A disclosure existing does nothing if every caller drops it on the floor, so the mere existence of a disclosure does not guarantee Law Zero compliance. — unsupported, unfaithful
  - The quote states the premise about disclosure existing doing nothing, but the claim adds the generalized conclusion that existence does not guarantee Law Zero compliance.

**Missed**
- The listed CTX0001 through CTX0008 items are candidate diagnostics, not necessarily final ones.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In Continuum Engine, which parties are currently hard to tamper with is a changing answer.
  - The evidence says the answer about parties that are currently hard to tamper with is changing, and the claim asserts exactly that changing status.
- **PASS** Today in Continuum Engine, the reasoner is a partial check.
  - The evidence directly states that today the reasoner is a partial check, and the claim preserves the temporal qualifier.
- **FAIL** In Continuum Engine, a hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Status)
  - The evidence says a hosted frontier model is a party the operator cannot silently modify, and the claim asserts that same present-tense fact rather than a normative rule.
- **PASS** In Continuum Engine, if the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence says the model can notice by declining unsupported assertions or flagging one-sided context, and the claim preserves the condition and the two permitted behaviours.
- **PASS** In Continuum Engine, the separation of powers between the store and the model is genuine, if accidental.
  - The evidence calls the separation genuine if accidental, and the claim identifies the parties involved from the immediately surrounding sentence.
- **PASS** The reasoner's role as a partial check in Continuum Engine is temporary.
  - The evidence says "It is temporary" in the context of today's reasoner as a partial check, and the claim states that the partial-check role is temporary.
- **FAIL** In Continuum Engine, local models are already viable for the reasoner role and will only get easier to run well. — not atomic
  - The evidence says local models are already viable here and will only get easier to run well, and the claim adds the reasoner-role context while also bundling a present status with a future trend.
- **PASS** In Continuum Engine, LM Studio is the default provider for the reasoner.
  - The evidence says LM Studio is the default provider, and the claim specifies that provider as belonging to the reasoner context, which is how the section uses it.
- **PASS** In Continuum Engine, a locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command, at which point the operator controls both the record and the reasoner and the separation is gone.
  - The evidence states that a locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate, with the stated consequence that the operator controls both record and reasoner.
- **PASS** In Continuum Engine, no safeguard may depend on model behaviour.
  - The evidence directly states the rule that no safeguard may depend on model behaviour, and the claim asserts it unchanged.
- **FAIL** In Continuum Engine, if enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence gives the conditional consequence that enforcement relying on the LLM noticing evaporates when needed, and the claim states that same conditional consequence.
- **PASS** In Continuum Engine, the strongest argument for keeping the Four Laws mechanical and in the data layer is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The evidence says that consequence is the strongest argument for keeping the Four Laws mechanical and in the data layer, and the claim asserts that rationale.
- **PASS** In Continuum Engine, the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The evidence says the same consequence is the strongest argument for Law Zero being a correspondence property rather than a model judgement, and the claim asserts that rationale.
- **PASS** In Continuum Engine, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence directly states the chosen durable defence is tamper-evidence, not incorruptibility, and the claim asserts that same choice.
- **FAIL** In Continuum Engine, the two tamper-evidence mechanisms are not yet built. — unfaithful
  - The evidence says the two mechanisms are neither built, but the claim's "not yet built" adds a future expectation that the text does not state.
- **PASS** In Continuum Engine, one of the two tamper-evidence mechanisms is hash-chained lineage.
  - The section lists hash-chained lineage as one of the two mechanisms, and the quoted heading names that mechanism.
- **PASS** In Continuum Engine, each context_lineage row carries a hash of its predecessor.
  - The evidence directly states that each context_lineage row carries a hash of its predecessor, and the claim repeats it without adding anything.
- **PASS** In Continuum Engine, retroactive edits stop being silent under hash-chained lineage because the chain breaks.
  - The evidence says retroactive edits stop being silent because the chain breaks, and the claim makes the hash-chained lineage context explicit.
- **FAIL** In Continuum Engine, an operator can still change the audit under hash-chained lineage, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence says an operator can still change the audit but not invisibly, and the claim states that same capability under the hash-chained lineage mechanism.
- **PASS** In Continuum Engine, the other tamper-evidence mechanism is model identity as provenance.
  - The section lists model identity as provenance as the second mechanism, and the quoted heading names that mechanism.
- **PASS** In Continuum Engine, AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence directly states what AuthorKind.Agent should record, and the claim repeats the intended requirement without adding anything.
- **PASS** In Continuum Engine, a model swap or fine-tune becomes a visible discontinuity under model identity as provenance, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence says a model swap or fine-tune becomes a visible discontinuity and assertions stay distinguishable, and the claim makes the model-identity mechanism explicit.
- **FAIL** In Continuum Engine, both tamper-evidence mechanisms are cheap additions to context_lineage. — not standalone
  - The evidence says both mechanisms are cheap additions to context_lineage, but the claim's "both tamper-evidence mechanisms" relies on the prior list to identify the subject.
- **PASS** In Continuum Engine, context_lineage is already append-only.
  - The evidence directly says context_lineage is already append-only, and the claim asserts that present status.
- **FAIL** In Continuum Engine, neither tamper-evidence mechanism prevents capture; both make capture legible afterwards. — not standalone, wrong kind (should be Behaviour)
  - The evidence says neither mechanism prevents capture and both make it legible afterwards, but the claim's "neither tamper-evidence mechanism" relies on the prior list to identify the subject.
- **PASS** In Continuum Engine, making capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence says making capture legible afterwards is the only category of defence that survives the operator being the adversary, and the claim states that same design conclusion.

**Missed**
- If the store is captured but the model is not, the model can notice.
- The Four Laws are kept mechanical and in the data layer.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** In the Context Store, when two laws conflict, the lower-numbered law wins.
  - The quoted evidence directly states that the lower number wins when two laws conflict.
- **FAIL** The lower-number-wins rule handles ordering between conflicting laws of the Context Store. — unsupported, unfaithful
  - The quoted evidence states only the lower-number-wins rule and does not say that it handles ordering.
- **FAIL** The lower-number-wins rule does not handle cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported, unfaithful
  - The quoted evidence does not say the rule does not handle cases where every option violates something.
- **FAIL** The harder shape of conflict in the Context Store is cases where every available option violates something, and refusing to choose is itself a choice with consequences. — unsupported, unfaithful
  - The quoted evidence does not define the harder shape of conflict described in the claim.
- **FAIL** Restraint-only ethics have nothing to say about cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported, unfaithful
  - The quoted evidence does not mention restraint-only ethics or the claimed limitation.
- **FAIL** "Do no harm" fails in cases where every option violates something because it assumes a null action exists. — unsupported, unfaithful
  - The quoted evidence does not mention 'do no harm', failure, or the assumption of a null action.
- **FAIL** The trolley problem is the standing counterexample to "do no harm". — unsupported, unfaithful
  - The quoted evidence does not mention the trolley problem as a counterexample.
- **FAIL** The Context Store has genuine trolley cases — not hypotheticals, but paths that execute on every request. — unsupported, unfaithful
  - The quoted evidence does not say the system has genuine trolley cases that execute on every request.
- **FAIL** The context budget trolley case is that including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — unsupported, unfaithful
  - The quoted evidence concerns law-number precedence, not the context budget trolley case.
- **FAIL** For the context budget, there is no null action because injecting nothing is also a choice, and usually the worse one. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted evidence does not address the context budget case or why it has no null action.
- **FAIL** The retention window trolley case is that pruning old reference events destroys record, while unbounded growth makes the store unusable, which loses everything. — unsupported, unfaithful
  - The quoted evidence does not describe the retention window trolley case.
- **FAIL** For the retention window, there is no null action because unbounded growth makes the store unusable, which loses everything. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted evidence does not address the retention window case or its absence of a null action.
- **FAIL** The erasure request trolley case is that honouring it destroys the record, while refusing it harms the person, and retaining by default is a decision, not neutrality. — unsupported, unfaithful
  - The quoted evidence does not describe the erasure request trolley case.
- **FAIL** For an erasure request, there is no null action because refusing harms the person and retaining by default is a decision, not neutrality. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted evidence does not address the erasure request case or why it has no null action.
- **FAIL** The contested claim under budget trolley case is that surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — unsupported, unfaithful
  - The quoted evidence does not describe the contested claim under budget trolley case.
- **FAIL** For a contested claim under budget, there is no null action because omitting both sides also removes the disagreement from view. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted evidence does not address the contested claim case or why it has no null action.
- **FAIL** The retrieval noise (ε) trolley case is that accepting occasional retrieval failure is the lever, and determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported, unfaithful
  - The quoted evidence does not describe the retrieval noise trolley case.
- **FAIL** For retrieval noise (ε), there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted evidence does not address retrieval noise or why it has no null action.
- **FAIL** In the Context Store, assembly is structurally a trolley problem. — unsupported, unfaithful
  - The quoted evidence does not say that assembly is structurally a trolley problem.
- **FAIL** In the Context Store, assembly is structurally a trolley problem because every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — unsupported, unfaithful, wrong kind (should be Definition)
  - The quoted evidence does not explain why assembly is a trolley problem.
- **FAIL** In the Context Store, every context is a decision about what to omit. — unsupported, unfaithful
  - The quoted evidence does not say that every context is a decision about what to omit.
- **FAIL** In the Context Store, omission is the exact harm the Second Law exists to prevent. — unsupported, unfaithful, wrong kind (should be Definition)
  - The quoted evidence does not connect omission to the purpose of the Second Law.
- **FAIL** The laws of the Context Store are in tension with the operational reality of the system on every single request. — unsupported, unfaithful
  - The quoted evidence does not state that the laws are in tension with operational reality.
- **FAIL** Pretending the tension between the Context Store's laws and operational reality does not exist would make the laws decorative. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence does not mention pretending about the tension or decorative laws.
- **FAIL** Restraint-only ethics have nothing to say about the context store's trolley cases. — wrong kind (should be Status)
  - The quoted evidence says restraint-only ethics have nothing to say in the referenced situation, which the claim resolves as the store's trolley cases.
- **PASS** The 'do no harm' principle assumes that a null action exists.
  - The quoted evidence directly states that 'do no harm' assumes a null action exists.
- **FAIL** In the context store, the trolley problem is the standing counterexample to the assumption that a null action exists. — unsupported, unfaithful
  - The quoted evidence calls the trolley problem a standing counterexample but does not say it counters the null-action assumption specifically.
- **PASS** The context store has genuine trolley cases — not hypotheticals, but paths that execute on every request.
  - The quoted evidence directly says the system has genuine trolley cases that execute on every request.
- **FAIL** In the context budget trolley case, the lever is that including entry A means excluding entry B. — wrong kind (should be Definition)
  - The quoted evidence identifies the context budget lever as including entry A means excluding entry B.
- **PASS** In the context budget trolley case, there is no null action because injecting nothing is also a choice, and usually the worse one.
  - The quoted evidence explains that injecting nothing is also a choice and usually the worse one, supporting the no-null-action claim.
- **FAIL** In the retention window trolley case, the lever is that pruning old reference events destroys the record. — wrong kind (should be Definition)
  - The quoted evidence identifies the retention window lever as pruning old reference events destroying record.
- **PASS** In the retention window trolley case, there is no null action because unbounded growth makes the store unusable, which loses everything.
  - The quoted evidence explains that unbounded growth makes the store unusable and loses everything, supporting the no-null-action claim.
- **FAIL** In the erasure request trolley case, the lever is that honouring an erasure request destroys the record. — wrong kind (should be Definition)
  - The quoted evidence identifies the erasure request lever as honouring it destroying the record.
- **PASS** In the erasure request trolley case, there is no null action because refusing an erasure request harms the person, and retaining by default is a decision, not neutrality.
  - The quoted evidence explains that refusing harms the person and retaining by default is a decision, supporting the no-null-action claim.
- **FAIL** In the contested-claim-under-budget trolley case, the lever is that surfacing one side may be worse than surfacing neither. — wrong kind (should be Definition)
  - The quoted evidence identifies the contested claim lever as surfacing one side may be worse than surfacing neither.
- **PASS** In the contested-claim-under-budget trolley case, there is no null action because omitting both sides also removes the disagreement from view.
  - The quoted evidence explains that omitting both also removes the disagreement from view, supporting the no-null-action claim.
- **FAIL** In the retrieval-noise (ε) trolley case, the lever is accepting occasional retrieval failure. — wrong kind (should be Definition)
  - The quoted evidence identifies the retrieval noise lever as accepting occasional retrieval failure.
- **PASS** In the retrieval-noise (ε) trolley case, there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10).
  - The quoted evidence explains that determinism entrenches the ranking's own bias, supporting the no-null-action claim.
- **PASS** In the context store, assembly is structurally a trolley problem.
  - The quoted evidence directly states that assembly is structurally a trolley problem.
- **PASS** In the context store, every context is a decision about what to omit.
  - The quoted evidence directly states that every context is a decision about what to omit.
- **PASS** In the context store, omission is the exact harm the Second Law exists to prevent.
  - The quoted evidence directly states that omission is the exact harm the Second Law exists to prevent.
- **PASS** The context store's laws are in tension with the operational reality of the system on every single request.
  - The quoted evidence directly states that the laws are in tension with operational reality on every single request.
- **FAIL** If the tension between the context store's laws and operational reality were ignored, the laws would become decorative. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence says pretending otherwise makes the laws decorative, not that ignoring the tension would have that effect.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, the Design Principles should be applied with judgment.
  - The opening sentence instructs the reader to apply judgment to these design principles, so the claim is a sound rule.
- **PASS** The Continuum Engine Design Principles describe why, and are meant to be used to reason about novel situations.
  - The evidence states that these principles describe why and are to be used to reason about novel situations, which is their purpose.
- **PASS** In Continuum Engine, the 'Async all the way' principle forbids the use of `.Result`, `.Wait()`, and `Task.Run()`.
  - The quoted principle explicitly forbids `.Result`, `.Wait()`, and `Task.Run()`, matching the claim.
- **PASS** In Continuum Engine, every public method accepts and propagates a CancellationToken.
  - The evidence directly states that every public method accepts and propagates a `CancellationToken`.
- **PASS** In Continuum Engine, business logic must never be placed in endpoints.
  - The principle explicitly says there must be no business logic in endpoints, supporting the prohibition.
- **PASS** In Continuum Engine, the architectural layering is Endpoints → services → repos/clients.
  - The quoted arrow describes the endpoint-to-service-to-repository/client layering as the design structure.
- **FAIL** In Continuum Engine, the boundary between endpoints, services, and repos/clients is strict. — wrong kind (should be Design)
  - The quote says the boundary is strict, which is a design property rather than an independent actionable rule.
- **PASS** In Continuum Engine, multi-step logic in repo operations is unified into single SQL using CTEs or multi-table UPDATEs.
  - The imperative says to unify multi-step logic into single SQL using CTEs or multi-table UPDATEs, matching the claim.
- **FAIL** In Continuum Engine, Postgres owns atomicity. — wrong kind (should be Design)
  - The evidence says to let Postgres own atomicity, which is a design dependency rather than an explicit decision between named alternatives.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The principle explicitly states that CAS return values are never discarded.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence defines a `false` CAS return value as meaning the precondition failed.
- **PASS** In Continuum Engine, when a CAS return value is false, the developer must throw or log.
  - The instruction “Throw or log” gives the required response when a CAS return value is false.
- **FAIL** In Continuum Engine, failure paths get equal design attention to success paths. — unsupported, unfaithful
  - The evidence says failure paths get equal design attention but does not state that the comparison is specifically to success paths.
- **PASS** In Continuum Engine, for every workflow phase, developers must consider what happens if the phase fails after the prior phase succeeded.
  - The section asks the designer to consider, for every workflow phase, what happens if it fails after the prior phase succeeded.
- **PASS** In Continuum Engine, when a workflow phase fails, developers must determine whether the state is recoverable.
  - The section’s question about whether the state is recoverable is part of the required failure-path consideration.
- **PASS** In Continuum Engine, tenant verification must be performed on every mutation.
  - The principle explicitly requires tenant verification on every mutation.
- **PASS** In Continuum Engine, tenant verification is required on every mutation because each HTTP call is an independent trust boundary.
  - The evidence gives the required rule and its reason: each HTTP call is an independent trust boundary.
- **PASS** In Continuum Engine, a call must never rely on a prior call's tenant validation.
  - The evidence says never rely on a prior call’s validation in the tenant-verification context, matching the claim.
- **PASS** In Continuum Engine, Redis is the fast path.
  - The evidence explicitly states that Redis is the fast path.
- **PASS** In Continuum Engine, Postgres is truth.
  - The evidence explicitly states that Postgres is truth.
- **PASS** In Continuum Engine, the architecture must not be flipped to Postgres-first without being asked.
  - The evidence says do not flip to Postgres-first without being asked, matching the rule.
- **PASS** In Continuum Engine, cached projections must be invalidated after a CAS operation when rowsAffected > 0.
  - The evidence requires invalidating cached projections after CAS when `rowsAffected > 0`.
- **FAIL** In Continuum Engine, cached projections are invalidated via SafeRemoveAsync. — unsupported, unfaithful, not standalone, wrong kind (should be Rule)
  - The evidence ties invalidation via `SafeRemoveAsync` to the condition `rowsAffected > 0`, which this claim omits.
- **PASS** In Continuum Engine, cache invalidation is best-effort and must never block on cache failure.
  - The evidence says cache invalidation is best-effort and must never block on cache failure.
- **PASS** In Continuum Engine, data should be streamed, not buffered.
  - The principle explicitly says to stream rather than buffer.
- **PASS** In Continuum Engine, the gateway must not perform full-output serialization.
  - The evidence explicitly forbids full-output serialization in the gateway.
- **PASS** In Continuum Engine, the gateway streams data from Redis directly to the HTTP response.
  - The evidence describes streaming from Redis to the HTTP response in the gateway context.
- **PASS** In Continuum Engine, buffers must be reused in hot loops.
  - The evidence explicitly says to reuse buffers in hot loops.
- **PASS** In Continuum Engine, one cancellation token is used; connect and iterate tokens must not be split.
  - The principle says to use one cancellation token and not split connect versus iterate tokens.
- **PASS** In Continuum Engine, the [EnumeratorCancellation] attribute makes WithCancellation() additive.
  - The evidence directly states that `[EnumeratorCancellation]` makes `WithCancellation()` additive.
- **PASS** In Continuum Engine, existence checks on hot paths are folded into mutation SQL; no separate SELECT is used.
  - The hotpath discipline says to fold existence checks into mutation SQL and not use a separate SELECT.
- **PASS** In Continuum Engine, JSONB deserialization and full-row loads must not occur on streaming paths.
  - The evidence explicitly forbids JSONB deserialization and full-row loads on streaming paths.
- **PASS** In Continuum Engine, redundant failure handling must be avoided; before adding error handling at a higher layer, developers must verify the lower layer doesn't already handle it.
  - The evidence requires verifying lower-layer handling before adding higher-layer error handling to avoid redundancy.
- **PASS** In Continuum Engine, after removing an enum variant, developers must search for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence requires searching for string literals, comments, mirrored enum variants, and documentation after removing an enum variant.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **FAIL** Continuum Engine needs Docker Desktop and LM Studio running. — wrong kind (should be Design)
  - The evidence states that Continuum needs Docker Desktop and LM Studio running, which supports the claim, but this is a dependency fact rather than an action rule.
- **PASS** In Continuum Engine, Docker Desktop and LM Studio must never be shut down as part of a task.
  - The evidence says never shut either down as part of a task, which matches the claim’s prohibition.
- **PASS** The one exception to not shutting down LM Studio in Continuum Engine is the VRAM-leak restart described in `docs/models/LOCAL_LLM.md`.
  - The evidence names LM Studio’s one exception as the VRAM-leak restart in the specified document, matching the claim.
- **PASS** In Continuum Engine, Docker must be started only with the command `docker desktop start`.
  - The evidence says Docker must be started only with `docker desktop start`, matching the claim.
- **PASS** The command `docker desktop start` is idempotent.
  - The evidence says the command is idempotent, which directly supports the claim.
- **PASS** In Continuum Engine, Docker must never be force-killed.
  - The evidence says never force-kill Docker, which matches the claim.
- **PASS** In Continuum Engine, Docker's Reset to factory defaults must never be used, because it deletes the persistent volumes.
  - The evidence prohibits Reset to factory defaults and gives the reason that it deletes persistent volumes, matching the claim.
- **PASS** Docker's Reset to factory defaults deletes the persistent volumes.
  - The evidence says Reset to factory defaults deletes persistent volumes, which directly supports the claim.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, such as a background task or a tool call.
  - The evidence says never launch Docker from a process that may be killed, with the examples background task or tool call, matching the claim.
- **PASS** When Docker is killed along with its parent process, Docker exits uncleanly and the socket files it leaves behind crash its next start.
  - The evidence says Docker killed with its parent exits uncleanly and leaves socket files that crash the next start, matching the claim.
- **PASS** In Continuum Engine, the AppHost's pre-launch starts Docker detached.
  - The evidence says the AppHost’s pre-launch starts Docker detached, matching the claim.
- **PASS** The AppHost's pre-launch starts Docker detached because Docker killed along with its parent exits uncleanly and the socket files it leaves crash its next start.
  - The evidence says the AppHost’s pre-launch starts Docker detached for this reason, and the immediately preceding sentence supplies the stated reason.
- **PASS** In Continuum Engine, a destructive command's path must never be built from a value that could be empty.
  - The evidence says never build a destructive command’s path from a value that could be empty, matching the claim.
- **FAIL** In Continuum Engine, before building a destructive command's path, the value must be asserted to be absolute and non-empty, and the path must be printed first. — unfaithful
  - The evidence requires asserting that the value is absolute and non-empty and printing it first, but the claim adds a “before building” temporal frame not stated in the evidence.
- **PASS** In Continuum Engine, a shell's working directory is often the repository root.
  - The evidence says a shell’s working directory is often the repository root, matching the claim.

**Missed**
- Continuum Engine requires making sure Docker Desktop and LM Studio are running.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **FAIL** In Continuum Engine, the target framework is .NET 10 with C# 14.0. — wrong kind (should be Design)
  - The evidence states the required target version, and the claim asserts that target without adding a normative force.
- **PASS** In Continuum Engine, code must not target older frameworks than .NET 10 / C# 14.0.
  - The evidence explicitly prohibits targeting older frameworks, which is exactly the rule the claim states.
- **PASS** In Continuum Engine, the only data access libraries used are Dapper and Npgsql.
  - The evidence says only Dapper and Npgsql are allowed, and the claim restates that restriction as the data-access libraries used.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - The evidence states all three SQL constraints, and the claim asserts exactly those constraints.
- **FAIL** In Continuum Engine, schema and seed changes are made by editing the original init script, not by adding a new script. — unsupported, unfaithful, not atomic
  - The quoted evidence only says changes edit the original init script and does not support the added prohibition on adding a new script.
- **PASS** In Continuum Engine, schema changes are made by editing the CREATE statement in Continuum.PostgreSql/Scripts/00_init/.
  - The evidence directs changing the CREATE in the 00_init path for schema work, which is what the claim states.
- **PASS** In Continuum Engine, seed data changes are made by editing the row in Scripts/01_seed/.
  - The evidence directs changing the row in Scripts/01_seed for seed work, which is what the claim states.
- **PASS** In Continuum Engine, update scripts must never be added.
  - The evidence explicitly says never add an update script, which is exactly the claim.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script.
  - The evidence explains that DbUp’s name-based journaling prevents re-running an edited script, and the section identifies the edited script as the init script.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script, as described in Continuum.AppHost/README.md.
  - The evidence instructs rebuilding the dev database to apply the edited script and points to the README, which the claim states.
- **PASS** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests.
  - The evidence says the dev database’s data is disposable and dropped after extraction tests, which the claim states.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states the init scripts alone must always build the current database, which is the claim.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - The evidence says existing update scripts get folded in and deleted, and the section’s context makes the init scripts the fold-in target.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence directly states that Temporal workflows are deterministic, which the claim asserts.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Activities, not in Temporal workflows themselves.
  - The evidence says non-determinism is only inside Activities, which entails that it is not in the workflows themselves.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - The evidence states clients never see Redis keys and only Gateway URLs plus attach tokens, which the claim restates.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence directly states that Gateways never call inference providers.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence directly states that only Workers execute inference.
- **PASS** In Continuum Engine, Span-based overloads of CommunityToolkit are preferred.
  - The evidence says to prefer Span-based CommunityToolkit overloads, which the claim states as a preference.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - The evidence requires zero-copy behavior with no intermediate byte arrays, which the claim states as a requirement.
- **PASS** In Continuum Engine, code must be benchmarked before assuming performance characteristics.
  - The evidence says to benchmark before assuming, and the claim states that benchmarking is required before assuming performance.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - The evidence says to write a BenchmarkDotNet benchmark when new code touches hot or allocation-sensitive paths, which the claim states.
- **FAIL** In Continuum Engine, BenchmarkDotNet benchmarks are written in src/Core/Utilities/Continuum.Benchmarks, and older suites in src/Benchmarks/ move there as they are touched. — not atomic
  - The evidence gives both the target benchmark path and the migration of older suites, so it supports both assertions in the claim.
- **PASS** In Continuum Engine benchmarks, [MemoryDiagnoser] and [ShortRunJob] are used to measure allocations empirically.
  - The evidence says to use [MemoryDiagnoser] and [ShortRunJob] to measure allocations empirically, which the claim states.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - The evidence says to commit the benchmark alongside the code so the decision is reproducible, which the claim states.
- **PASS** In Continuum Engine, numbers are evidence for performance decisions, not gut feel.
  - The evidence says gut feel is not evidence and numbers are, and the claim restates that in the performance-decision context.
- **PASS** In Continuum Engine, a parameter must never be fitted on a metric that a weaker setting improves for free.
  - The evidence explicitly prohibits fitting a parameter on a metric a weaker setting improves for free, which the claim states.
- **FAIL** In Continuum Engine, fitting on recall alone drives the retrieval threshold until the gate stops firing, because recall rises monotonically as the threshold falls, improving the headline number while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence describes the causal effect of fitting on recall alone, and the claim states that same mechanism.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - The evidence says to fit on a balanced objective of recall and correct abstention, which the claim states.
- **PASS** In Continuum Engine, where a mechanism has an invariant, it is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence says to apply a mechanism invariant as an admissibility filter over the parameter grid, which the claim states.
- **PASS** On 2026-09-21, the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units; as a judgement call it would have been judged wrong.
  - The evidence records the dated rejection and the counterfactual judgement, which the claim states.
- **PASS** In Continuum Engine, the primary source must be read directly and not summarised.
  - The evidence says to read the primary source and not summarise it, which the claim states as a direct-reading requirement.
- **FAIL** In Continuum Engine, a search summary is not a citation. — wrong kind (should be Definition)
  - The evidence directly states that a search summary is not a citation.
- **FAIL** On 2026-09-21, four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after installing pdftotext -layout, the re-read overturned five claims, three about the codebase's own activation spec. — unsupported, unfaithful, not atomic, wrong kind (should be Status)
  - The evidence records the dated summary-work incident and the five overturned claims, and the claim adds an explicit Continuum Engine qualifier not stated for all four sources.
- **PASS** In Continuum Engine, pdftotext is available and should be used; if a paper is not already in docs/research/, curl -sk should be used to fetch it.
  - The evidence says pdftotext is available, should be used, and that curl -sk should fetch papers not already in docs/research/.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary with an explanation, so the recheck list already exists when access arrives.
  - The evidence says unreadable sources should be marked secondary with a reason so a recheck list exists, which the claim states.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - The evidence explicitly prohibits quoting an example model’s settings as an architecture default.
- **PASS** ACT-R tutorial models set :rt to −2, :ans to 0.4, and :lf to 0.63, but the architecture defaults are 0.0, nil, and 1.0 respectively.
  - The evidence gives the tutorial values and the architecture defaults, and the claim states both sets with the correct mapping.
- **FAIL** In Continuum Engine, multiple secondary sources repeat ACT-R tutorial numbers as canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - The evidence describes secondary sources repeating tutorial numbers and the resulting propagation into fitted constants, which the claim states.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - The evidence says defaults come from the reference manual or source, never from a worked example, which the claim states.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence directly prohibits an evaluation corpus from containing documents describing the evaluation.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in docs/research/memory/ overstated recall by 8 points for an entire session. — not atomic, wrong kind (should be Behaviour)
  - The evidence describes the general contamination mechanism and a specific 8-point recall overstatement, and the claim combines both assertions.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - The evidence states that hand-maintained exclusion lists fail because contaminating documents are written after the list, which the claim states.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence says to enforce it in code by failing the run on arm or probe identifiers, which the claim states as the code-enforced mechanism.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** The Relay uses two transports for ephemeral push notifications.
  - The evidence states that there are two transports for ephemeral push notifications, which is exactly what the claim asserts.
- **PASS** The Relay's Raw WebSocket transport uses ContinuumWebSocket<T> and is client-agnostic, supporting Go, Rust, and Python.
  - The evidence names the Raw WebSocket transport as ContinuumWebSocket<T> and lists it as client-agnostic for Go, Rust, and Python, matching the claim.
- **PASS** The Relay's SignalR transport uses RelayHub and is convenient for .NET and JS clients via hub groups.
  - The evidence identifies the SignalR transport as RelayHub and describes it as convenient for .NET/JS via hub groups, supporting the claim.
- **PASS** The Relay provides best-effort delivery for its notifications.
  - The evidence says the Relay is best-effort, and in the context of push-notification transports this is a faithful statement of best-effort delivery.
- **PASS** In the Relay, durability comes from Redis Streams for replay and Postgres for truth.
  - The evidence states that durability comes from Redis Streams for replay and Postgres for truth, exactly as the claim says.
- **PASS** In the Relay, clients are responsible for handling reconnection.
  - The evidence says clients handle reconnection, and in a coding-rules context that supports the responsibility claim.

**Missed**
- Both Relay transports broadcast the same RelayEvent.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **PASS** In Continuum Engine, the single generic WebSocket wrapper lives in Continuum.Sockets.
  - The evidence states the single generic wrapper is in Continuum.Sockets, so the location claim is sound.
- **PASS** In Continuum Engine, ILogger<ContinuumWebSocket<T>> is always the first constructor parameter of ContinuumWebSocket<T>.
  - The evidence explicitly says ILogger<ContinuumWebSocket<T>> is always the first constructor parameter.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> uses WebSocketStream for all I/O.
  - The evidence commands using WebSocketStream for all I/O, supporting the claim.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> never uses manual ArrayPool buffering.
  - The evidence's 'no manual ArrayPool buffering' supports the prohibition against manual ArrayPool buffering.
- **PASS** In Continuum Engine, the state properties of ContinuumWebSocket<T> (IsOpen, IsFaulted, NeedsReconnecting) are derived, not mutated.
  - The evidence says the listed state properties are derived rather than mutated.
- **PASS** In Continuum Engine, the state properties of ContinuumWebSocket<T> are IsOpen, IsFaulted, and NeedsReconnecting.
  - The evidence lists IsOpen, IsFaulted, and NeedsReconnecting as the state properties.
- **PASS** In Continuum Engine, the Closed property of ContinuumWebSocket<T> is defined as Task.WhenAny(_readTask, _writeTask).
  - The evidence defines Closed as Task.WhenAny(_readTask, _writeTask).
- **PASS** In Continuum Engine, ReconnectAsync(WebSocket) in ContinuumWebSocket<T> swaps the socket and restarts loops, preserving channel references.
  - The evidence states ReconnectAsync swaps the socket, restarts loops, and preserves channel references.
- **PASS** In Continuum Engine, ReconnectAsync(WebSocket) preserves channel references when swapping the socket and restarting loops.
  - The evidence includes preserving channel references as part of ReconnectAsync's behavior.
- **PASS** In Continuum Engine, a client-side ContinuumWebSocket<T> requires an explicit connect; there is no auto-connect.
  - The evidence gives explicit connect and no auto-connect as client-side rules.
- **PASS** In Continuum Engine, RelayDisconnectedException signals failure on the client side of ContinuumWebSocket<T>.
  - The evidence states RelayDisconnectedException signals failure on the client side.
- **PASS** In Continuum Engine, the server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct).
  - The evidence states server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine, the debugging rule 'Decompose first, guess never' means that when something isn't working end-to-end, developers should not keep restarting the full system hoping for different output.
  - The quoted rule states exactly that in end-to-end failures one should not keep restarting the full system, and the claim restates that named rule without adding conditions.
- **PASS** In Continuum Engine, when something isn't working end-to-end, a developer should write the smallest possible integration test that isolates the suspect layer.
  - The evidence is the imperative to write the smallest possible integration test isolating the suspect layer, and the claim correctly ties it to the preceding end-to-end-failure condition.
- **FAIL** In Continuum Engine debugging, a test that finds a bug in 2 seconds is always better than the 47th AppHost restart. — wrong kind (should be Rule)
  - The evidence asserts the comparative superiority of the 2-second test over the 47th AppHost restart, so the claim is textually sound, but the kind should be Rule rather than Decision because it states a normative preference, not a made choice.
- **PASS** Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure.
  - The evidence directly states that Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure, which the claim restates exactly.
- **FAIL** In Continuum Engine debugging, the integration test harness exists to be used for writing focused tests against failing layers. — unsupported, unfaithful, wrong kind (should be Purpose)
  - The evidence only says the harness exists and should be used, without stating that its purpose is to write focused tests against failing layers, so the claim adds an unsupported purpose.
- **PASS** In Continuum Engine, when debugging a specific failing layer, a developer should write a focused test against the specific layer that's failing.
  - The evidence is the imperative to write a focused test against the failing layer, and the claim supplies the obvious debugging context without changing the instruction.
- **PASS** In Continuum Engine, the 'Strip the stack' debugging rule means that if the workflow isn't processing, developers should not debug through Console → API → Temporal → Worker.
  - The evidence gives the named rule and its exact prohibition, and the claim faithfully restates that the workflow-not-processing case should not use full-stack debugging.
- **PASS** In Continuum Engine, if the workflow isn't processing, a developer should connect a TemporalClient directly, start a workflow, signal it, and query it.
  - The evidence lists the exact direct TemporalClient diagnostic steps, and the claim restates them as the required action when the workflow is not processing.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly works, the problem is upstream.
  - The evidence says if the direct TemporalClient path works, the problem is upstream, which is a diagnostic consequence the claim states correctly.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly doesn't work, the problem is in the workflow.
  - The evidence says if the direct TemporalClient path does not work, the problem is in the workflow, which the claim restates without changing the conditional diagnosis.
- **PASS** In Continuum Engine, the 'Strip the stack' debugging rule advocates a binary search approach, not full-stack prayer.
  - The evidence contrasts binary search with full-stack prayer, and the claim correctly identifies that as the approach advocated by the named rule, making Decision the best available kind.

**Missed**
- In Continuum Engine debugging, developers should use the existing integration test harness.
- After writing a focused test in Continuum Engine debugging, developers should run it, read the assertion failure, and fix the code.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine's Code Style, code follows existing patterns.
  - The General rule directly says to follow existing patterns, which is exactly the asserted code-style rule.
- **PASS** In Continuum Engine's Code Style, comments are written only when they explain non-obvious behavior.
  - The quoted general rule prohibits comments except when they explain non-obvious behavior, so the claim is sound.
- **PASS** In Continuum Engine's Code Style, primary constructors are used where the codebase already does.
  - The evidence states to use primary constructors where the codebase does, matching the claim.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is used in `Core/` only.
  - The evidence limits `ConfigureAwait(false)` to `Core/`, which the claim asserts as a rule.
- **PASS** In Continuum Engine's Code Style, comments are simple, succinct, and written only when needed.
  - The comment header says comments are simple, succinct, and only when needed, exactly as claimed.
- **PASS** In Continuum Engine's Code Style, a comment is one line unless one line genuinely will not do.
  - The evidence gives the one-line-only-unless-impossible comment rule, so the claim is supported.
- **PASS** In Continuum Engine's Code Style, a `<summary>` is usually enough for a comment.
  - The evidence says a `<summary>` is usually enough, and the claim keeps that usual qualification.
- **PASS** In Continuum Engine's Code Style, `<remarks>` is used only for a trap that will cost someone an afternoon.
  - The evidence restricts reaching for `<remarks>` to a serious trap, which the claim states as the only case.
- **PASS** In Continuum Engine's Code Style, comments never include history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence forbids history in code and lists the examples given in the claim.
- **FAIL** In Continuum Engine, tracking history is git's job and the journal's job, not the code's. — unsupported, unfaithful, wrong kind (should be Rule)
  - The quote only says the omitted antecedent is git's and the journal's job; it does not state that code does not handle it.
- **PASS** In Continuum Engine's Code Style, comments never include rationale essays such as restating the design doc, re-arguing a decision, or explaining what a rename touched.
  - The evidence forbids rationale essays and names the listed kinds, so the claim is sound.
- **PASS** In Continuum Engine's Code Style, if the reader needs the design doc, the comment links the doc.
  - The evidence says to link the doc when the reader needs it, which the claim states as the comment's action.
- **PASS** In Continuum Engine's Code Style, comments describe the trap, not the code; if the line reads plainly, the comment says nothing.
  - The evidence says to comment traps rather than plain code, and the claim combines those two parts of the same rule.
- **PASS** In Continuum Engine's Code Style, a comment like `// Redis is the fast path` above a Redis call is considered noise.
  - The evidence explicitly labels that Redis example as noise, so the claim is supported.
- **PASS** In Continuum Engine's Code Style, eight lines of doc comment on a `const string` is always wrong; comment length must earn itself.
  - The evidence states the length principle and the eight-line const string example as one length rule.
- **PASS** In Continuum Engine's Code Style, if a comment is longer than the thing it describes, the comment is cut or moved to a doc.
  - The evidence says to cut an over-long comment or move it to a doc, matching the claim.
- **PASS** In Continuum Engine's Code Style, braces are always used and never omitted.
  - The formatting section requires braces and forbids omitting them.
- **PASS** In Continuum Engine's Code Style, a single-line if statement is formatted as `if (condition) { statement; }`.
  - The evidence gives the single-line brace format for if statements.
- **PASS** In Continuum Engine's Code Style, braces in multi-line statements are placed on separate lines.
  - The evidence says multi-line braces go on separate lines.
- **PASS** In Continuum Engine's Code Style, `ILogger<T>` is always the first constructor/method parameter.
  - The formatting rule requires `ILogger<T>` as the first constructor/method parameter.
- **PASS** In Continuum Engine's Code Style, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The SQL rule places those fields directly above their first using method.
- **PASS** In Continuum Engine's Code Style, INSERT/UPDATE statements use one column per line for clean diffs.
  - The SQL rule requires one column per line in INSERT/UPDATE and gives the clean-diff reason.
- **PASS** In Continuum Engine's Code Style, explicit anonymous types are used for Dapper binding, and records/DTOs are never passed directly.
  - The SQL rule requires explicit anonymous types for Dapper binding and forbids records/DTOs.
- **PASS** In Continuum Engine's Code Style, JSONB constructor parameters are named `{Property}Json` with type `string?` for Dapper mapping.
  - The JSONB rule names constructor parameters `{Property}Json` of type `string?` for Dapper mapping.
- **PASS** In Continuum Engine's Code Style, computed typed JSONB properties deserialize once at construction.
  - The evidence describes the JSONB pattern's computed typed properties as deserializing once at construction.
- **PASS** In Continuum Engine's Code Style, JSONB columns are aliased in SQL with the pattern `metadata AS MetadataJson`.
  - The JSONB SQL alias example supports the rule that JSONB columns are aliased to the Json-suffix name.
- **PASS** In Continuum Engine's Code Style, JSONB writes bind back to the column name.
  - The evidence says JSONB writes bind back to the column name.
- **PASS** In Continuum Engine's Code Style, the repository never touches `System.Text.Json`.
  - The evidence says the repository never touches System.Text.Json.
- **PASS** In Continuum Engine's Code Style, cache code is extracted into reusable `static` helpers with `<T>`.
  - The cache rule says to extract reusable static generic helpers.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a read failure returns null.
  - The best-effort cache rule says a read failure returns null.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a write failure is swallowed.
  - The best-effort cache rule says a write failure is swallowed.
- **FAIL** In Continuum Engine's Code Style, cache handling logs warnings on failures. — unsupported, unfaithful
  - The quote says to log warnings in cache best-effort handling but does not state that warnings are only on failures.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) for its testing.
  - The evidence states the test stack is xUnit v3 plus ValueTask-based IAsyncLifetime, which is exactly the design fact asserted.
- **PASS** In Continuum Engine, collection-scoped fixtures are shared via ICollectionFixture<T>.
  - The evidence says collection-scoped fixtures are provided via ICollectionFixture<T>, and collection-scoped use is appropriately read as sharing.
- **PASS** In Continuum Engine, t.Run() compound tests are forbidden.
  - The evidence explicitly says there are no t.Run() compound tests, so the prohibition is directly supported.
- **PASS** In Continuum Engine, unit tests live with their project.
  - The evidence is the explicit rule that unit tests live with their project.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder.
  - The evidence gives the exact naming and placement rule for sibling test projects.
- **PASS** In Continuum Engine, a unit test project's reference graph must be kept as narrow as the project it covers.
  - The imperative to keep the test assembly’s reference graph narrow is a direct statement of the required practice.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - The evidence states that a unit test project pulling in half the solution has stopped being a unit test, which is the boundary definition asserted.
- **FAIL** Continuum Engine keeps unit test reference graphs narrow because consolidating unit tests caused assembly overreach, where one test project transitively referenced everything and a change anywhere rebuilt and re-ran the lot. — wrong kind (should be Rule)
  - The quoted evidence gives the reason for the deliberate narrow-reference-graph practice, and the section makes the antecedent clear, so the rule-with-reason is supported.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, located at src/Aspire/.
  - The evidence explicitly locates integration tests in Continuum.Integration.Tests under src/Aspire/.
- **PASS** Continuum.Integration.Tests has one project, one PlatformFixture, and one Aspire platform boot, so containers start once rather than once per assembly.
  - The evidence describes the integration test setup as one project, one PlatformFixture, and one Aspire boot with the stated container-start consequence.
- **PASS** Continuum.Integration.Tests uses one PlatformFixture and one Aspire platform boot so that containers start once rather than once per assembly.
  - The evidence gives the purpose of the single fixture/boot setup: containers start once rather than per assembly.
- **FAIL** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")]. — wrong kind (should be Rule)
  - The evidence says the shared item is shared via [Collection("Platform")], and the immediately preceding sentence identifies it as the PlatformFixture.
- **FAIL** Continuum.Integration.Tests requires Docker. — wrong kind (should be Design)
  - The evidence states the integration test project requires Docker, which is a dependency/design fact rather than a command.
- **PASS** Continuum.Integration.Tests has a folder structure of Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, and Services/.
  - The evidence lists exactly the folder structure asserted for Continuum.Integration.Tests.
- **PASS** In Continuum.Integration.Tests, the Infrastructure/ folder contains fixtures, credentials, and null doubles.
  - The evidence explicitly parenthesizes Infrastructure/ as containing fixtures, credentials, and null doubles.
- **PASS** In Continuum Engine, the dividing line between unit tests and integration tests is Docker, not layer.
  - The evidence states that the dividing line is Docker, not layer, which is a choice of classification criterion.
- **PASS** In Continuum Engine, a test that needs a live container is an integration test and belongs in the consolidated project (Continuum.Integration.Tests).
  - The evidence gives the rule that live-container tests are integration tests in the consolidated project, and the section identifies that project as Continuum.Integration.Tests.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - The evidence says NSubstitute-only tests belong next to their project, which is the placement rule asserted.
- **PASS** Continuum.Models.Tests is the exception: it holds every model test, unit and integration, because all model code is one project.
  - The evidence names Continuum.Models.Tests as the exception that holds all model tests, with the reason that all model code is one project.
- **PASS** Continuum.Models.Tests store tests need only Postgres, so they run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection.
  - The evidence states that model store tests need only Postgres and run on the shared PostgresFixture in their own collection.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence says tests that drive hosts or Temporal, including the named end-to-end examples, still belong in Continuum.Integration.Tests.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - The evidence is the explicit rule that model-requiring tests load nothing themselves.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded and calls Assert.Skip naming the profile to load when the model isn't loaded.
  - The evidence describes the test behaviour: checking load state and calling Assert.Skip with the profile name when unloaded.
- **FAIL** In Continuum Engine, a model-needing test must skip when the model isn't loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Rule)
  - The evidence gives the skip behaviour and the LM Studio reason for it, so the rule-with-reason is supported, though its kind is Rule rather than Purpose.

