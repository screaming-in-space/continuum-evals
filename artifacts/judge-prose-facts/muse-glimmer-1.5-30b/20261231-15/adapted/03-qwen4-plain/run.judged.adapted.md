# Judgement — 1

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The quoted sentence directly defines Asimov's laws as action-directing with a robot that must act to prevent harm.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it, which is exactly what a memory store must not become.
  - The evidence states that framing invites deciding what is good and acting on it, exactly what a memory store must not become, matching the rule and its reason.
- **PASS** The Hippocratic model fits the Context Store's laws better than Asimov's laws.
  - In context the Hippocratic model is said to fit better than the Asimov model discussed immediately before, which supports the comparative choice.
- **PASS** Primum non nocere is a restraint.
  - The evidence explicitly states primum non nocere is a restraint.
- **PASS** The four laws of the Context Store are restraints, just as primum non nocere is a restraint.
  - The evidence states restraint is what these four are, supporting that the four laws are restraints like primum non nocere.
- **FAIL** None of the four laws of the Context Store tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - The evidence states none of the laws tells the store to pursue truth, promote good claims, or suppress bad ones, defining their non-directive character.
- **PASS** Every one of the four laws of the Context Store is a prohibition.
  - The evidence explicitly states every one is a prohibition.
- **PASS** The four laws of the Context Store express a single obligation: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The quoted slogan gives the three imperatives and the surrounding section identifies them as the four laws' single obligation.
- **FAIL** The Context Store must not be destroyed. — unsupported, unfaithful
  - The evidence says 'Do not destroy it', where 'it' is the information, not that the Context Store itself must not be destroyed.
- **PASS** The Context Store must not make information unreachable.
  - The evidence says 'Do not make it unreachable', where 'it' is the information, supporting the store not making information unreachable.
- **PASS** The Context Store must not let information go unchallengeable.
  - The evidence says 'Do not let it go unchallengeable', where 'it' is the information, supporting the corresponding prohibition.
- **PASS** The Context Store must not obscure where information came from.
  - The evidence says 'Do not obscure where it came from', supporting the prohibition on obscuring information's origin.
- **PASS** The four laws of the Context Store address the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - The evidence lists deletion, burial, silencing, and laundering as the four ways information gets lost to which the laws apply.
- **FAIL** A store that only ever refrains is one that can be corrected. — wrong kind (should be Behaviour)
  - The evidence states a store that only ever refrains is one that can be corrected, describing its behaviour and resulting correctability.
- **FAIL** A store that acts on its own judgement of what is true is one that has to be right. — wrong kind (should be Behaviour)
  - The evidence states a store acting on its own judgement of truth has to be right, describing its behaviour and resulting burden.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence states an earlier draft said simply 'first, lose nothing', supporting the historical claim.
- **FAIL** The earlier draft's principle "first, lose nothing" was abandoned because it is unachievable, and unachievable principles get quietly abandoned — the failure mode described under "The honest problem with spirit clauses." — unsupported, unfaithful, not atomic, wrong kind (should be Status)
  - The evidence states unachievable principles get quietly abandoned in general, but does not state this earlier draft was abandoned because of that, and the claim bundles that event with the general tendency.
- **FAIL** The Context Store loses things constantly and by necessity. — wrong kind (should be Behaviour)
  - The evidence states this system loses things constantly and by necessity, describing its behaviour rather than a dated status.
- **PASS** The Context Store loses information through context budgets forcing omission, retention windows pruning events, and erasure requests destroying rows.
  - The evidence lists context budgets forcing omission, retention windows pruning events, and erasure requests destroying rows as the loss mechanisms.
- **FAIL** A principle that context budgets, retention windows, and erasure requests all violate is a principle nobody can act on. — wrong kind (should be Definition)
  - The evidence states a principle that those necessary mechanisms all violate is one nobody can act on, characterizing such a principle.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence explicitly states primum non nocere is not a prohibition on harm.
- **FAIL** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm. — not atomic, wrong kind (should be Definition)
  - The claim combines the independent fact that surgeons cut people with the separate definitional conclusion about primum non nocere, answering two different questions.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence defines primum non nocere as a priority ordering, a thumb on the scale against intervention, not a ban.
- **FAIL** The four laws of the Context Store should be read as strong prohibitions with a defined resolution when they collide. — wrong kind (should be Rule)
  - The evidence prescribes reading the four laws as strong prohibitions with a defined resolution when they collide, a normative reading rule.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - The evidence states 'do no harm' gives no guidance when every option harms and there is no null action, describing what that principle provides.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The evidence states this system has trolley cases, and the preceding sentence defines them as cases where every option harms with no null action.

**Missed**
- The two medical-analogy clarifications cut against the simple reading of primum non nocere.
- 'Do no harm' gives no guidance in the one situation where guidance is most needed, when every option harms and there is no null action.
- The Context Store's trolley cases should be resolved under Precedence, referenced by the section.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **PASS** Law Zero of the Context Store states: do not misrepresent what you hold.
  - The quoted prohibition, under the Law Zero heading, supports the claim that Law Zero states it, with no added content.
- **PASS** Law Zero was stated as "be truthful" in an earlier draft of the Context Store laws.
  - The evidence states the earlier 'be truthful' wording, and the claim adds only the identifying Context Store context.
- **PASS** The earlier "be truthful" version of Law Zero was unusable.
  - The evidence states that version was unusable, and the claim asserts only that unusability.
- **PASS** Four mechanical prohibitions are not enough for the Context Store, because rules govern only the cases they reach.
  - The evidence gives both the insufficiency of four prohibitions and the scope reason, which the claim reproduces as a rule with its reason.
- **FAIL** Everything beyond the rules in the Context Store is discretion, and discretion is where a system is actually shaped. — not atomic
  - The evidence combines a definition of everything else as discretion with a separate claim that discretion is where a system is shaped, so the claim contains two different assertions.
- **PASS** A Context Store can satisfy all four laws and still be dishonest.
  - The evidence directly states a store can satisfy all four laws and still be dishonest, matching the claim.
- **PASS** A Context Store can satisfy the "nothing deleted" letter of the Context Store laws but violate the spirit by ordering results so the inconvenient thing is never seen.
  - The table row directly gives the nothing-deleted letter and ordering that hides the inconvenient thing, matching the claim.
- **FAIL** A Context Store can satisfy the "everything reachable" letter of the Context Store laws but violate the spirit by making something reachable only by a path so obscure nobody walks it. — unfaithful
  - The table row gives reachability by an obscure path, but the claim adds 'only', making the path exclusive in a way the evidence does not state.
- **PASS** A Context Store can satisfy the "contradiction surfaced" letter of the Context Store laws but violate the spirit by surfacing a contradiction with one side framed as fringe.
  - The table row directly gives contradiction surfaced with one side framed as fringe, matching the claim.
- **PASS** A Context Store can satisfy the "full provenance provided" letter of the Context Store laws but violate the spirit by providing provenance in a form nobody can read.
  - The table row directly gives full provenance provided in an unreadable form, matching the claim.
- **PASS** Satisfying the letter of the Context Store laws while violating the spirit is called malicious compliance.
  - In context, 'That' refers to satisfying the letter while violating the spirit, which the claim correctly expands as the definition of malicious compliance.
- **PASS** A rules-only system invites malicious compliance.
  - The evidence directly states a rules-only system invites malicious compliance, matching the claim.
- **PASS** Law Zero of the Context Store forbids malicious compliance.
  - In context, 'it' is malicious compliance, which the claim correctly expands in stating Law Zero forbids it.

**Missed**
- The earlier 'be truthful' version was unusable because of the difficulty with spirit clauses.
- The four mechanical prohibitions are insufficient not because they are incomplete, but because rules govern only the cases they reach.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** Principles like "Be truthful" and "Do no evil" are unusable as written not because they are vague but because they are levers whose force depends on who defines the words. — unsupported, unfaithful, not atomic, wrong kind (should be Definition)
  - The quote establishes unusability because the principles are levers, but it does not state that their force depends on who defines the words, which the claim adds from the next sentence.
- **FAIL** The force of principles like "Be truthful" depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — not atomic
  - The evidence states both that force depends entirely on the definer and that redefinition is far cheaper than changing code.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making compliance unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence states that a spirit clause launders the current definition and makes the Law Zero compliance claim unfalsifiable when the audited party controls the definition.
- **FAIL** "Don't be evil" failed not when it was removed but for years before that, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The evidence states exactly that 'Don't be evil' failed for years before removal while meaning whatever its author said it meant.
- **FAIL** When a definition closes on itself — good is what we do, and we do good — the principle is not merely weak but actively providing cover. — wrong kind (should be Behaviour)
  - The evidence states exactly that a self-closing definition makes a principle not merely weak but actively providing cover.
- **PASS** Law Zero is deliberately not a claim about truth or goodness.
  - The evidence states exactly that Law Zero is deliberately not a claim about truth or goodness, expressing a deliberate scope choice.
- **PASS** Law Zero is a correspondence property: it asks whether what the system shows matches what the system holds.
  - The evidence defines Law Zero as a correspondence property asking whether what the system shows matches what it holds.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides — what the system shows and what the system holds — are inspectable.
  - The evidence states it is much harder to redefine because both sides are inspectable, and the claim correctly identifies those sides from the preceding definition.
- **FAIL** In the Context Store, if the store holds a claim with one corroborating author and thin activation and the interface presents it as settled, that is a misrepresentation regardless of whether the claim is true or whether anyone agrees on what "truth" means. — wrong kind (should be Definition)
  - The evidence gives the exact thin-corroboration example and states it is a misrepresentation whether or not the claim is true or truth is agreed on.
- **PASS** Under Law Zero, nobody has to adjudicate the world to adjudicate the mismatch between what the system shows and what the system holds.
  - The evidence states nobody has to adjudicate the world to adjudicate the mismatch, and the claim correctly identifies the mismatch as shows versus holds.
- **PASS** Law Zero's narrowing costs reach and buys teeth.
  - The evidence states exactly that the narrowing costs reach and buys teeth, describing the trade-off of the deliberate narrowing.
- **FAIL** Law Zero says nothing about whether the store's contents are good. — wrong kind (should be Definition)
  - The evidence states Law Zero says nothing about whether contents are good, which defines its scope rather than imposing a must or must-not action.
- **PASS** Law Zero says only that the store may not lie about itself.
  - The evidence states Law Zero says only that the store may not lie about itself, which is a prohibition on misrepresenting itself.
- **PASS** The Context Store must never present a thin retrieval as a confident one.
  - The evidence says 'Do not present a thin retrieval as a confident one', which the claim restates as a must-never prohibition for the Context Store.
- **PASS** The Context Store must never smooth away uncertainty because the interface looks better without it.
  - The evidence says not to smooth away uncertainty because the interface looks better without it, which the claim restates with its reason intact.
- **PASS** The Context Store should say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The evidence says to say 'I do not recall anything relevant' rather than filling with the least-irrelevant thing, and the claim's weaker 'should' does not overstate it.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence states exactly that a system that cannot express ignorance will confabulate, describing its behaviour rather than its construction.
- **PASS** The Context Store must show the reasoning when asked, including when the reasoning is unflattering.
  - The evidence says to show the reasoning when asked, including when it is unflattering, which the claim restates as a must for the Context Store.
- **PASS** The Context Store must never imply more corroboration, more authority, or more currency than the record supports.
  - The evidence says not to imply more corroboration, authority, or currency than the record supports, which the claim restates as a must-never prohibition.
- **FAIL** Under Law Zero, a store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The evidence states a store can be wrong about the world and still be truthful, defining truthfulness under Law Zero rather than imposing an action rule.
- **FAIL** Under Law Zero, a store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The evidence states a store cannot be truthful while misrepresenting what it holds, defining the condition for truthfulness rather than imposing an action rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **PASS** The Third Law as first drafted covered only contradiction, and that was not enough because it failed to distinguish between consensus and unexamined claims.
  - The evidence states the first draft covered only contradiction and that was not enough, and the following text gives the consensus-versus-unexamined distinction as the reason, so the claim is sound.
- **PASS** In the Context Store, a consensus claim is one from several independent authors, grounded in sources, and exercised in use.
  - The evidence directly gives several independent authors, grounded in sources, and exercised in use as the meaning of consensus.
- **PASS** In the Context Store, an unexamined claim is one that one person said once and nobody ever checked.
  - The evidence directly gives one person saying it once and nobody checking as the meaning of unexamined.
- **PASS** Consensus and unexamined claims are opposite epistemic situations that are indistinguishable if the only thing surfaced is conflict.
  - The evidence directly states these are opposite epistemic situations indistinguishable when only conflict is surfaced.
- **PASS** A Context Store that only flags disagreement confuses absence of evidence with evidence of absence, reliably presenting an unexamined claim as if it were a consensus.
  - The evidence identifies the absence-of-evidence confusion and says a store flagging only disagreement reliably presents the second, unexamined case as the first, consensus case.
- **PASS** R7 requires that concreteness is reported, not assumed.
  - The evidence is the R7 heading stating concreteness is reported, not assumed.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, never exercised.
  - The evidence directly states every result carries the listed deficits: ungrounded, uncorroborated, currency unassessed, and never exercised.
- **PASS** Under R7, the deficits on a result are meant to serve as disclosure, not as a score to be optimised.
  - The evidence states the deficits are not a score to be optimised but disclosure, and the claim correctly restates that as their intended function under R7.
- **PASS** R7 is not an additional feature bolted onto Law Zero; it is Law Zero itself.
  - The evidence directly contrasts R7 as not an additional feature bolted onto Law Zero with it being Law Zero itself.
- **PASS** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit of the store forbids.
  - The evidence directly states presenting a thin unexamined claim with corroborated confidence misrepresents the store and is what its spirit forbids.
- **PASS** Covering contradiction alone was an under-implementation of a rule already stated in the Context Store.
  - The evidence directly states covering contradiction alone was an under-implementation of a rule already stated.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > The system flags; it never fabricates

- **PASS** In the Context Store, a concreteness deficit is never repaired automatically.
  - The evidence states that a concreteness deficit is never repaired automatically and the claim repeats that prohibition with the Context Store as subject, so it is sound.
- **PASS** The Context Store never sharpens a vague claim, invents a citation, or infers an expiry to repair a concreteness deficit.
  - The evidence states the system does not sharpen a vague claim, invent a citation, or infer an expiry and the claim restates those three prohibitions as applying to repairing a concreteness deficit, so it is sound.
- **PASS** The Context Store never sharpens, invents, or infers to repair a concreteness deficit because doing so would manufacture the specificity it is supposed to be reporting the absence of, which is a worse failure than the vagueness.
  - The evidence gives the three prohibitions plus the reason that they would manufacture reported-absent specificity and be worse than vagueness and the claim restates the rule with that reason, so it is sound.
- **PASS** In the Context Store, concreteness deficits accumulate into a work queue.
  - The evidence states deficits accumulate into a work queue and the claim restates that accumulation for concreteness deficits in the Context Store, so it is sound.
- **FAIL** In the Context Store, resolving concreteness deficits is the neuromancer's job, and it is the neuromancer's main job. — wrong kind (should be Behaviour)
  - The evidence states resolving the deficits is the neuromancer's job and its main one and the claim restates that assignment without adding a prohibition, so it is sound as a behavioural statement rather than a rule.
- **PASS** In the Context Store, concreteness deficits are resolved by grounding, corroborating, bounding the currency, or superseding outright.
  - The evidence lists grounding, corroborating, bounding the currency, or superseding outright as the ways of resolving them and the claim restates that list for concreteness deficits, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** The Fourth Law of the Context Store requires that every claim carries immutable provenance.
  - The evidence states under the Fourth Law that every claim carries immutable provenance, and the claim restates that as a Fourth Law requirement, so it is sound.
- **PASS** The Fourth Law of the Context Store requires that every retrieval decision is explainable.
  - The evidence states under the Fourth Law that every retrieval decision is explainable, and the claim restates that as a Fourth Law requirement, so it is sound.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The evidence says without this there is no way to audit whether the first three held, and the claim expands this to the two stated requirements and identifies them as the Context Store laws, so it is sound.
- **PASS** In the Context Store, the context_lineage table records who, where, how and when, and is append-only.
  - The evidence says context_lineage records who, where, how and when and is append-only, and the claim restates those properties for the Context Store, so it is sound.
- **PASS** The Fourth Law of the Context Store is enforced by context_lineage recording who, where, how and when in an append-only fashion, defined in 012_create-context-lineage.sql.
  - The table lists context_lineage under Enforced by and 012_create-context-lineage.sql under Where, and the claim restates that enforcement and location, so it is sound.
- **PASS** The Fourth Law of the Context Store allows no anonymous path: every write produces a lineage row.
  - The evidence says there is no anonymous path and every write produces a lineage row, and the claim restates both as a Fourth Law rule, so it is sound.
- **PASS** In the Context Store, the no-anonymous-path rule is enforced by ReplaceSourceAsync and CreateLineageAsync.
  - The table lists ReplaceSourceAsync and CreateLineageAsync as the Where for the no-anonymous-path row, and the claim restates them as the enforcement location for that rule, so it is sound.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The evidence says ActivationTrace returns the full decomposition for every candidate scored, and the claim restates that behaviour for the Context Store, so it is sound.
- **PASS** The Fourth Law's requirement for explainable retrieval decisions is enforced by ActivationTrace returning the full decomposition for every candidate scored, as documented in 04_ACTIVATION.
  - The table lists ActivationTrace returning the full decomposition for every candidate scored under Enforced by and 04_ACTIVATION under Where, and the claim restates that as enforcement of explainability, so it is sound.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The evidence says why something was not retrieved is answerable, not just why it was, and the claim restates that contrast for the Context Store, so it is sound.
- **FAIL** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded are used to explain why something was not retrieved. — unsupported, unfaithful
  - The evidence lists ActivationTrace.Retrieved and ValidityExcluded jointly as the Where for answerability about both retrieved and not-retrieved cases, but the claim asserts both explain why something was not retrieved, misattributing Retrieved to non-retrieval.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the Context Store's enforcement hierarchy, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence states that a law nobody can violate beats a law everybody is told not to violate, and the claim asserts exactly that ranking within the Context Store enforcement hierarchy.
- **PASS** In the Context Store, each law should be pushed as far up the enforcement list as the law will go.
  - The evidence states the laws should be pushed as far up the list as each one will go, and the claim asserts exactly that should for each Context Store law.
- **PASS** Tier 1 (Impossible) of the Context Store's enforcement tiers uses types and absent API surface as its mechanism.
  - The evidence row lists types and absent API surface under Mechanism for Tier 1 Impossible, and the claim asserts exactly that mechanism.
- **PASS** Tier 1 (Impossible) of the Context Store's enforcement tiers covers most of the First and Fourth Laws.
  - The evidence row lists most of the First and Fourth Laws under Covers for Tier 1 Impossible, and the claim asserts exactly that coverage.
- **PASS** Tier 2 (Detected) of the Context Store's enforcement tiers uses Roslyn analyzers as its mechanism.
  - The evidence row lists Roslyn analyzers under Mechanism for Tier 2 Detected, and the claim asserts exactly that mechanism.
- **PASS** Tier 2 (Detected) of the Context Store's enforcement tiers covers what the type system cannot express.
  - The evidence row lists what the type system cannot express under Covers for Tier 2 Detected, and the claim asserts exactly that coverage.
- **PASS** Tier 3 (Reviewed) of the Context Store's enforcement tiers uses the Law Zero test, answered in writing, as its mechanism.
  - The evidence row lists the Law Zero test, answered in writing, under Mechanism for Tier 3 Reviewed, and the claim asserts exactly that mechanism.
- **PASS** Tier 3 (Reviewed) of the Context Store's enforcement tiers covers judgement calls in the gaps.
  - The evidence row lists judgement calls in the gaps under Covers for Tier 3 Reviewed, and the claim asserts exactly that coverage.
- **PASS** Tier 4 (Visible) of the Context Store's enforcement tiers uses the record itself as its mechanism.
  - The evidence row lists the record itself under Mechanism for Tier 4 Visible, and the claim asserts exactly that mechanism.
- **PASS** Tier 4 (Visible) of the Context Store's enforcement tiers covers everything, after the fact.
  - The evidence row lists everything, after the fact, under Covers for Tier 4 Visible, and the claim asserts exactly that coverage.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** The name "ethics linter" is the wrong name for the Tier 2 tool because it implies the tool encodes morality, which would give whoever controls that encoding authority over what counts as moral. — unsupported, unfaithful
  - The quote only says 'ethics linter' is the wrong name, while the claim adds the morality-encoding and authority reason that is not in the quoted evidence.
- **FAIL** If the Tier 2 tool claims to encode morality, whoever controls that encoding controls what counts as moral, turning the redefinition attack into a shipped NuGet package with the authority of a build error. — wrong kind (should be Definition)
  - The quote states the control consequence and NuGet/build-error framing, but the claim is a conditional causal explanation, not a must or must-never rule.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The quote directly states a linter does not determine correctness and detects patterns known to precede defects.
- **FAIL** The linter approach is better suited for Tier 2 because a linter does not determine correctness but detects patterns known to precede defects, which is a more appropriate epistemic posture. — unsupported, unfaithful, not atomic
  - The quote supports 'better suited' and pattern detection, but not the added 'more appropriate epistemic posture' characterization.
- **PASS** A linter's pattern detection is heuristic, false-positive-prone, and suppressible.
  - The quoted adjectives support the heuristic, false-positive-prone and suppressible characteristics, stated for the linter's detection in context.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The quote directly states a linter never says code is good and only flags a smell, which describes behaviour rather than prescribing a rule.
- **FAIL** The linter's epistemic posture of never saying code is good and only flagging that something smells is the right posture for the Tier 2 tool. — unsupported, unfaithful
  - The quote only says the posture is right here, while the claim adds the never-good / only-smells definition of that posture from the preceding sentence.
- **PASS** Continuum.Analyzers checks Law violations rather than virtue.
  - The quote directly states Continuum.Analyzers checks Law violations rather than virtue.
- **PASS** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, enforcing Law First.
  - The table row directly gives CTX0001, the DELETE pattern outside the cascade, and Law First.
- **FAIL** Diagnostic CTX0002 detects an UPDATE against the context_lineage table, which is append-only, enforcing Law First. — not atomic
  - The row supports the CTX0002 UPDATE detection and Law First, but the claim also asserts the separate append-only property of context_lineage.
- **FAIL** The context_lineage table is append-only. — wrong kind (should be Design)
  - The row supports that context_lineage is append-only, but this is a design property of the table, not a stated must/must-never rule.
- **PASS** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, enforcing Law First.
  - The table row directly gives CTX0003, the decayed or computed activation value written to a column, and Law First.
- **PASS** Diagnostic CTX0004 detects activation computed without a floor term, enforcing Law Second.
  - The table row directly gives CTX0004, activation computed without a floor term, and Law Second.
- **PASS** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern, enforcing Law Second.
  - The table row directly gives CTX0005, candidate filtering before scoring as the cascade anti-pattern, and Law Second.
- **PASS** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, enforcing Law Third and Law Zero.
  - The table row directly gives CTX0006, RecallResult consumed for .Included alone with disclosure fields discarded, and Third / Zero.
- **PASS** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, enforcing Law Third.
  - The table row directly gives CTX0007, rendering an entry without its ConcretenessDeficit flags, and Law Third.
- **PASS** Diagnostic CTX0008 detects a write path producing no lineage row, enforcing Law Fourth.
  - The table row directly gives CTX0008, a write path producing no lineage row, and Law Fourth.
- **PASS** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically, because the disclosure existing does nothing if every caller drops it on the floor.
  - The quote directly states CTX0006 is closest to catching a Law Zero violation mechanically, with the dropped-disclosure reason.
- **FAIL** A disclosure existing does nothing if every caller drops it on the floor, so the mere existence of a disclosure does not guarantee Law Zero compliance. — unsupported, unfaithful, not atomic
  - The quote supports disclosure doing nothing when callers drop it, but the claim adds the generalized 'does not guarantee Law Zero compliance' inference.

**Missed**
- The diagnostics are presented as candidate diagnostics, not as confirmed implemented behaviour.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In Continuum Engine, which parties are currently hard to tamper with is a changing answer.
  - The evidence says which parties are currently hard to tamper with and that the answer is changing, and the claim restates that current, changing assessment without addition.
- **PASS** Today in Continuum Engine, the reasoner is a partial check.
  - The evidence states 'Today, the reasoner is a partial check' and the claim preserves the today qualifier and subject.
- **FAIL** In Continuum Engine, a hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Behaviour)
  - The evidence describes a hosted frontier model's tamper-resistance, a descriptive property rather than a must or must-not rule, so the claim is sound but misclassified as a Rule.
- **PASS** In Continuum Engine, if the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence says that if the store is captured but the model is not, the model can decline unsupported assertions or flag one-sided context, exactly as claimed.
- **PASS** In Continuum Engine, the separation of powers between the store and the model is genuine, if accidental.
  - The evidence calls the separation of powers genuine, if accidental, and the claim preserves both the judgement and its qualifier in the current threat-model context.
- **PASS** The reasoner's role as a partial check in Continuum Engine is temporary.
  - The evidence's 'It is temporary' refers to the reasoner being a partial check, and the claim makes that antecedent explicit without adding strength.
- **PASS** In Continuum Engine, local models are already viable for the reasoner role and will only get easier to run well.
  - The evidence says local models are already viable here and will only get easier to run well, and the claim restates both parts with the reasoner context from the surrounding text.
- **PASS** In Continuum Engine, LM Studio is the default provider for the reasoner.
  - The evidence parenthetically identifies LM Studio as the default provider in the local-model context, and the claim names that provider role directly.
- **FAIL** In Continuum Engine, a locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command, at which point the operator controls both the record and the reasoner and the separation is gone. — wrong kind (should be Behaviour)
  - The evidence describes a locally-run model's ability to be fine-tuned, system-prompted or weight-edited to confabulate and the resulting loss of separation, which is behaviour of the model rather than a design specification.
- **PASS** In Continuum Engine, no safeguard may depend on model behaviour.
  - The evidence states 'No safeguard may depend on model behaviour' and the claim reproduces that prohibition.
- **FAIL** In Continuum Engine, if enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence describes enforcement leaning on the LLM evaporating when needed, a consequence rather than itself a must rule, so the claim is sound but misclassified as a Rule.
- **PASS** In Continuum Engine, the strongest argument for keeping the Four Laws mechanical and in the data layer is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The evidence presents the evaporation point as the strongest argument for keeping the Four Laws mechanical and in the data layer, a choice between mechanical enforcement and model-dependent enforcement.
- **PASS** In Continuum Engine, the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The evidence presents the same argument for making Law Zero a correspondence property rather than a model judgement, a choice between alternatives rather than a general rule statement.
- **PASS** In Continuum Engine, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence explicitly contrasts tamper-evidence with incorruptibility as the durable defence, a choice between alternatives.
- **PASS** In Continuum Engine, the two tamper-evidence mechanisms are not yet built.
  - The evidence introduces two mechanisms and says neither is built, so the claim accurately reports their unbuilt status.
- **PASS** In Continuum Engine, one of the two tamper-evidence mechanisms is hash-chained lineage.
  - The evidence lists hash-chained lineage as the first of the two mechanisms, and the claim identifies it as one of the two.
- **PASS** In Continuum Engine, each context_lineage row carries a hash of its predecessor.
  - The evidence states each context_lineage row carries a hash of its predecessor, exactly as claimed.
- **PASS** In Continuum Engine, retroactive edits stop being silent under hash-chained lineage because the chain breaks.
  - The evidence says retroactive edits stop being silent because the chain breaks, and the claim preserves the effect and its reason as one behaviour.
- **FAIL** In Continuum Engine, an operator can still change the audit under hash-chained lineage, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence says an operator can still change the audit but not invisibly, a descriptive limit of the mechanism rather than a prohibition, so the claim is sound but misclassified as a Rule.
- **PASS** In Continuum Engine, the other tamper-evidence mechanism is model identity as provenance.
  - The evidence lists model identity as provenance as the second of the two mechanisms, and the claim identifies it as the other mechanism.
- **PASS** In Continuum Engine, AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence says AuthorKind.Agent should record which model and version asserted a claim rather than merely 'an agent', an intended future behaviour for an unbuilt mechanism.
- **PASS** In Continuum Engine, a model swap or fine-tune becomes a visible discontinuity under model identity as provenance, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence says a model swap or fine-tune becomes a visible discontinuity and before-and-after assertions stay distinguishable, and the claim preserves both effects.
- **PASS** In Continuum Engine, both tamper-evidence mechanisms are cheap additions to context_lineage.
  - The evidence states both mechanisms are cheap additions to context_lineage, and the claim restates that design point without the append-only detail.
- **PASS** In Continuum Engine, context_lineage is already append-only.
  - The evidence describes context_lineage as already append-only, and the claim preserves the already qualifier.
- **FAIL** In Continuum Engine, neither tamper-evidence mechanism prevents capture; both make capture legible afterwards. — wrong kind (should be Behaviour)
  - The evidence states neither mechanism prevents capture while both make it legible afterwards, a description of what the mechanisms do and do not do rather than a design specification.
- **FAIL** In Continuum Engine, making capture legible afterwards is the only category of defence that survives the operator being the adversary. — wrong kind (should be Status)
  - The evidence presents making capture legible as the only defence category surviving an operator adversary, a present evaluative fact rather than a recorded choice between alternatives.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** In the Context Store, when two laws conflict, the lower-numbered law wins.
  - The evidence states that where two laws conflict the lower number wins, matching the claim's precedence rule.
- **FAIL** The lower-number-wins rule handles ordering between conflicting laws of the Context Store. — unsupported, unfaithful
  - The quoted sentence gives the precedence rule but does not state that it handles ordering.
- **FAIL** The lower-number-wins rule does not handle cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted sentence gives the precedence rule but does not state its limitation to cases where every option violates something.
- **FAIL** The harder shape of conflict in the Context Store is cases where every available option violates something, and refusing to choose is itself a choice with consequences. — unsupported, unfaithful
  - The quoted sentence does not define the harder shape as cases where every option violates something.
- **FAIL** Restraint-only ethics have nothing to say about cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted sentence mentions neither restraint-only ethics nor the harder shape of conflict.
- **FAIL** "Do no harm" fails in cases where every option violates something because it assumes a null action exists. — unsupported, unfaithful
  - The quoted sentence mentions neither 'do no harm' nor the assumption that a null action exists.
- **FAIL** The trolley problem is the standing counterexample to "do no harm". — unsupported, unfaithful
  - The quoted sentence does not identify the trolley problem as a counterexample to 'do no harm'.
- **FAIL** The Context Store has genuine trolley cases — not hypotheticals, but paths that execute on every request. — unsupported, unfaithful
  - The quoted sentence does not state that the Context Store has genuine trolley cases executing on every request.
- **FAIL** The context budget trolley case is that including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — unsupported, unfaithful, not atomic
  - The quoted sentence mentions neither the context budget nor entry A, entry B, or injecting nothing.
- **FAIL** For the context budget, there is no null action because injecting nothing is also a choice, and usually the worse one. — unsupported, unfaithful
  - The quoted sentence mentions neither the context budget nor the absence of a null action.
- **FAIL** The retention window trolley case is that pruning old reference events destroys record, while unbounded growth makes the store unusable, which loses everything. — unsupported, unfaithful, not atomic
  - The quoted sentence mentions neither the retention window nor pruning, unbounded growth, or losing everything.
- **FAIL** For the retention window, there is no null action because unbounded growth makes the store unusable, which loses everything. — unsupported, unfaithful
  - The quoted sentence mentions neither the retention window nor unbounded growth making the store unusable.
- **FAIL** The erasure request trolley case is that honouring it destroys the record, while refusing it harms the person, and retaining by default is a decision, not neutrality. — unsupported, unfaithful, not atomic
  - The quoted sentence mentions neither erasure requests nor honouring, refusing, or retaining by default.
- **FAIL** For an erasure request, there is no null action because refusing harms the person and retaining by default is a decision, not neutrality. — unsupported, unfaithful
  - The quoted sentence mentions neither erasure requests nor refusing, harming the person, or retaining by default.
- **FAIL** The contested claim under budget trolley case is that surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — unsupported, unfaithful, not atomic
  - The quoted sentence mentions neither contested claims under budget nor surfacing or omitting sides.
- **FAIL** For a contested claim under budget, there is no null action because omitting both sides also removes the disagreement from view. — unsupported, unfaithful
  - The quoted sentence mentions neither contested claims nor omitting both sides or removing the disagreement.
- **FAIL** The retrieval noise (ε) trolley case is that accepting occasional retrieval failure is the lever, and determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported, unfaithful, not atomic
  - The quoted sentence mentions neither retrieval noise, accepting retrieval failure, nor determinism entrenching bias.
- **FAIL** For retrieval noise (ε), there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported, unfaithful
  - The quoted sentence mentions neither retrieval noise nor determinism entrenching the ranking's bias.
- **FAIL** In the Context Store, assembly is structurally a trolley problem. — unsupported, unfaithful
  - The quoted sentence mentions neither assembly nor that it is structurally a trolley problem.
- **FAIL** In the Context Store, assembly is structurally a trolley problem because every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — unsupported, unfaithful, not atomic, wrong kind (should be Definition)
  - The quoted sentence mentions neither assembly, omission, contexts, nor the Second Law.
- **FAIL** In the Context Store, every context is a decision about what to omit. — unsupported, unfaithful
  - The quoted sentence mentions neither contexts nor decisions about what to omit.
- **FAIL** In the Context Store, omission is the exact harm the Second Law exists to prevent. — unsupported, unfaithful
  - The quoted sentence mentions neither omission nor the Second Law or its purpose.
- **FAIL** The laws of the Context Store are in tension with the operational reality of the system on every single request. — unsupported, unfaithful
  - The quoted sentence mentions neither tension with operational reality nor every single request.
- **FAIL** Pretending the tension between the Context Store's laws and operational reality does not exist would make the laws decorative. — unsupported, unfaithful
  - The quoted sentence mentions neither pretending the tension does not exist nor making the laws decorative.
- **FAIL** Restraint-only ethics have nothing to say about the context store's trolley cases. — wrong kind (should be Behaviour)
  - The evidence states restraint-only ethics have nothing to say there, in the context of the harder shape that includes the trolley cases, supporting the narrowed claim.
- **PASS** The 'do no harm' principle assumes that a null action exists.
  - The evidence states exactly that 'do no harm' assumes a null action exists.
- **PASS** In the context store, the trolley problem is the standing counterexample to the assumption that a null action exists.
  - The evidence calls the trolley problem the standing counterexample in the passage explaining the null-action assumption, supporting the claim's rephrasing.
- **PASS** The context store has genuine trolley cases — not hypotheticals, but paths that execute on every request.
  - The evidence states the system has genuine trolley cases that are not hypotheticals but paths executing on every request.
- **PASS** In the context budget trolley case, the lever is that including entry A means excluding entry B.
  - The table row states including entry A means excluding entry B for the context budget lever.
- **FAIL** In the context budget trolley case, there is no null action because injecting nothing is also a choice, and usually the worse one. — wrong kind (should be Behaviour)
  - The table row states injecting nothing is also a choice and usually the worse one, explaining the absence of a null action.
- **PASS** In the retention window trolley case, the lever is that pruning old reference events destroys the record.
  - The table row states pruning old reference events destroys record as the retention window lever.
- **FAIL** In the retention window trolley case, there is no null action because unbounded growth makes the store unusable, which loses everything. — wrong kind (should be Behaviour)
  - The table row states unbounded growth makes the store unusable and loses everything, explaining the absence of a null action.
- **PASS** In the erasure request trolley case, the lever is that honouring an erasure request destroys the record.
  - The table row states honouring an erasure request destroys the record as its lever.
- **FAIL** In the erasure request trolley case, there is no null action because refusing an erasure request harms the person, and retaining by default is a decision, not neutrality. — wrong kind (should be Behaviour)
  - The table row states refusing harms the person and retaining by default is a decision not neutrality, explaining the absence of a null action.
- **PASS** In the contested-claim-under-budget trolley case, the lever is that surfacing one side may be worse than surfacing neither.
  - The table row states surfacing one side may be worse than surfacing neither as the contested-claim lever.
- **FAIL** In the contested-claim-under-budget trolley case, there is no null action because omitting both sides also removes the disagreement from view. — wrong kind (should be Behaviour)
  - The table row states omitting both also removes the disagreement from view, explaining the absence of a null action.
- **PASS** In the retrieval-noise (ε) trolley case, the lever is accepting occasional retrieval failure.
  - The table row states accepting occasional retrieval failure as the retrieval-noise lever.
- **FAIL** In the retrieval-noise (ε) trolley case, there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — wrong kind (should be Behaviour)
  - The table row states determinism entrenches the ranking's own bias, explaining the absence of a null action.
- **PASS** In the context store, assembly is structurally a trolley problem.
  - The evidence states directly that assembly is structurally a trolley problem.
- **PASS** In the context store, every context is a decision about what to omit.
  - The evidence states every context is a decision about what to omit, and the claim states only that part.
- **FAIL** In the context store, omission is the exact harm the Second Law exists to prevent. — wrong kind (should be Purpose)
  - The evidence states omission is the exact harm the Second Law exists to prevent, which identifies the Second Law's purpose.
- **PASS** The context store's laws are in tension with the operational reality of the system on every single request.
  - The evidence states the laws are in tension with operational reality on every single request.
- **FAIL** If the tension between the context store's laws and operational reality were ignored, the laws would become decorative. — wrong kind (should be Rule)
  - The evidence states pretending otherwise would make the laws decorative, supporting the consequence without stating a chosen alternative.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, the Design Principles should be applied with judgment.
  - The evidence says 'Apply judgment' and the claim restates that the Design Principles should be applied with judgment.
- **PASS** The Continuum Engine Design Principles describe why, and are meant to be used to reason about novel situations.
  - The evidence says the principles describe why and should be used to reason about novel situations, matching the claim's purpose statement.
- **PASS** In Continuum Engine, the 'Async all the way' principle forbids the use of `.Result`, `.Wait()`, and `Task.Run()`.
  - The evidence forbids .Result, .Wait(), and Task.Run() under 'Async all the way', exactly as the claim states.
- **PASS** In Continuum Engine, every public method accepts and propagates a CancellationToken.
  - The evidence states every public method accepts and propagates CancellationToken, which the claim faithfully restates.
- **PASS** In Continuum Engine, business logic must never be placed in endpoints.
  - The evidence's heading 'No business logic in endpoints' supports the claim's prohibition on placing business logic in endpoints.
- **PASS** In Continuum Engine, the architectural layering is Endpoints → services → repos/clients.
  - The evidence gives the layering 'Endpoints → services → repos/clients', which the claim states as the architectural design.
- **FAIL** In Continuum Engine, the boundary between endpoints, services, and repos/clients is strict. — wrong kind (should be Design)
  - The evidence's 'Strict boundary' describes the structural boundary between layers rather than a separate prescriptive rule, so the claim is sound but is a design statement.
- **PASS** In Continuum Engine, multi-step logic in repo operations is unified into single SQL using CTEs or multi-table UPDATEs.
  - The evidence says to unify multi-step logic into single SQL using CTE or multi-table UPDATE, matching the claim.
- **FAIL** In Continuum Engine, Postgres owns atomicity. — wrong kind (should be Design)
  - The evidence says 'Let Postgres own atomicity', describing where atomicity responsibility sits in the design rather than a choice between named alternatives.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The evidence heading states CAS return values are never discarded, exactly as the claim asserts.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence states 'A false means the precondition failed', defining the meaning of a false CAS return value as claimed.
- **PASS** In Continuum Engine, when a CAS return value is false, the developer must throw or log.
  - In the bullet sequence, 'Throw or log' follows the explanation of a false CAS result, supporting the claim's response to a false value.
- **PASS** In Continuum Engine, failure paths get equal design attention to success paths.
  - The evidence heading says failure paths get equal design attention, supporting the claim's comparison to success paths.
- **PASS** In Continuum Engine, for every workflow phase, developers must consider what happens if the phase fails after the prior phase succeeded.
  - The evidence asks for every workflow phase what happens if it fails after the prior phase succeeded, supporting the claim's required consideration.
- **PASS** In Continuum Engine, when a workflow phase fails, developers must determine whether the state is recoverable.
  - The evidence's follow-up question 'Is the state recoverable?' supports the claim that recoverability must be determined on failure.
- **PASS** In Continuum Engine, tenant verification must be performed on every mutation.
  - The evidence heading states tenant verification on every mutation, matching the claim.
- **PASS** In Continuum Engine, tenant verification is required on every mutation because each HTTP call is an independent trust boundary.
  - The evidence pairs tenant verification on every mutation with each HTTP call being an independent trust boundary, supporting the claim and its reason.
- **PASS** In Continuum Engine, a call must never rely on a prior call's tenant validation.
  - The evidence says never rely on a prior call's validation, which the claim faithfully restates for tenant validation.
- **PASS** In Continuum Engine, Redis is the fast path.
  - The evidence states 'Redis is the fast path', matching the claim's design statement.
- **PASS** In Continuum Engine, Postgres is truth.
  - The evidence states 'Postgres is truth', matching the claim's design statement.
- **PASS** In Continuum Engine, the architecture must not be flipped to Postgres-first without being asked.
  - The evidence says 'Do not flip to Postgres-first without being asked', matching the claim's prohibition.
- **PASS** In Continuum Engine, cached projections must be invalidated after a CAS operation when rowsAffected > 0.
  - The evidence requires invalidating cached projections on rowsAffected > 0, matching the claim's condition and action.
- **PASS** In Continuum Engine, cached projections are invalidated via SafeRemoveAsync.
  - The evidence states cached projections are invalidated via SafeRemoveAsync, describing the mechanism as claimed.
- **PASS** In Continuum Engine, cache invalidation is best-effort and must never block on cache failure.
  - The evidence parenthetically states cache invalidation is best-effort and never blocks on cache failure, matching the claim.
- **PASS** In Continuum Engine, data should be streamed, not buffered.
  - The evidence heading 'Stream, don't buffer' supports the claim that data should be streamed rather than buffered.
- **PASS** In Continuum Engine, the gateway must not perform full-output serialization.
  - The evidence states there is no full-output serialization in the gateway, matching the claim's prohibition.
- **PASS** In Continuum Engine, the gateway streams data from Redis directly to the HTTP response.
  - The evidence's 'Stream Redis → HTTP response' in the gateway context supports the claim's streaming path from Redis to the HTTP response.
- **PASS** In Continuum Engine, buffers must be reused in hot loops.
  - The evidence says 'Reuse buffers in hot loops', matching the claim.
- **PASS** In Continuum Engine, one cancellation token is used; connect and iterate tokens must not be split.
  - The evidence states one cancellation token and not to split connect versus iterate tokens, matching the claim.
- **PASS** In Continuum Engine, the [EnumeratorCancellation] attribute makes WithCancellation() additive.
  - The evidence states [EnumeratorCancellation] makes WithCancellation() additive, exactly as the claim describes.
- **PASS** In Continuum Engine, existence checks on hot paths are folded into mutation SQL; no separate SELECT is used.
  - The evidence says to fold existence checks into mutation SQL with no separate SELECT, matching the claim.
- **PASS** In Continuum Engine, JSONB deserialization and full-row loads must not occur on streaming paths.
  - The evidence prohibits JSONB deserialization and full-row loads on streaming paths, matching the claim.
- **PASS** In Continuum Engine, redundant failure handling must be avoided; before adding error handling at a higher layer, developers must verify the lower layer doesn't already handle it.
  - The evidence prohibits redundant failure handling and requires verifying lower-layer handling first, matching the claim.
- **PASS** In Continuum Engine, after removing an enum variant, developers must search for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence lists searching for string literals, comments, mirrored variants in other enums, and documentation after removing an enum variant, matching the claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **FAIL** Continuum Engine needs Docker Desktop and LM Studio running. — wrong kind (should be Design)
  - The evidence states Continuum needs Docker Desktop and LM Studio running, which the claim restates with the full Continuum Engine name; this is a dependency, not a must-never rule.
- **PASS** In Continuum Engine, Docker Desktop and LM Studio must never be shut down as part of a task.
  - The evidence says never shut either down as part of a task, which the claim faithfully states as a never rule for both named services.
- **PASS** The one exception to not shutting down LM Studio in Continuum Engine is the VRAM-leak restart described in `docs/models/LOCAL_LLM.md`.
  - The evidence calls the VRAM-leak restart in docs/models/LOCAL_LLM.md LM Studio's one exception, matching the claim's exception to the shutdown rule.
- **PASS** In Continuum Engine, Docker must be started only with the command `docker desktop start`.
  - The evidence says start Docker only with `docker desktop start`, which the claim faithfully states as an only-with rule.
- **PASS** The command `docker desktop start` is idempotent.
  - In section context 'It is idempotent' refers to `docker desktop start`, and the claim states that property without adding anything.
- **PASS** In Continuum Engine, Docker must never be force-killed.
  - The evidence explicitly says never force-kill Docker, which the claim states alone without adding anything.
- **PASS** In Continuum Engine, Docker's Reset to factory defaults must never be used, because it deletes the persistent volumes.
  - The evidence says never use Reset to factory defaults, which deletes the persistent volumes, and the claim states the rule with that stated reason.
- **PASS** Docker's Reset to factory defaults deletes the persistent volumes.
  - The evidence states Reset to factory defaults deletes the persistent volumes, which the claim states as that action's effect.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, such as a background task or a tool call.
  - The evidence says never launch Docker from a process that may be killed, such as a background task or tool call, matching the claim.
- **PASS** When Docker is killed along with its parent process, Docker exits uncleanly and the socket files it leaves behind crash its next start.
  - The evidence states Docker killed with its parent exits uncleanly and its socket files crash its next start, which the claim restates as one causal consequence.
- **PASS** In Continuum Engine, the AppHost's pre-launch starts Docker detached.
  - In section context 'it' is Docker, and the evidence says the AppHost's pre-launch starts it detached, matching the claim's design statement.
- **PASS** The AppHost's pre-launch starts Docker detached because Docker killed along with its parent exits uncleanly and the socket files it leaves crash its next start.
  - The 'for this reason' in section context refers to the preceding unclean-exit and socket-file crash, so the claim's design statement with that reason is supported and faithful.
- **PASS** In Continuum Engine, a destructive command's path must never be built from a value that could be empty.
  - The evidence explicitly says never build a destructive command's path from a value that could be empty, matching the claim.
- **PASS** In Continuum Engine, before building a destructive command's path, the value must be asserted to be absolute and non-empty, and the path must be printed first.
  - The evidence says assert the value is absolute and non-empty and print it first, which the claim restates as the safeguard before building the destructive path.
- **FAIL** In Continuum Engine, a shell's working directory is often the repository root. — wrong kind (should be Behaviour)
  - The evidence states a shell's working directory is often the repository root, which the claim faithfully states; it is a general shell behaviour, not a temporal Status statement.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **FAIL** In Continuum Engine, the target framework is .NET 10 with C# 14.0. — wrong kind (should be Design)
  - Evidence lists .NET 10 / C# 14.0 as the platform, and the claim restates that target without adding the separate prohibition.
- **PASS** In Continuum Engine, code must not target older frameworks than .NET 10 / C# 14.0.
  - Evidence says 'Do not target older frameworks' after naming .NET 10 / C# 14.0, which the claim paraphrases as the prohibition.
- **PASS** In Continuum Engine, the only data access libraries used are Dapper and Npgsql.
  - Evidence states 'Dapper + Npgsql only', exactly the exclusive library claim made.
- **FAIL** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated. — not atomic
  - Evidence gives all three SQL properties, but the claim bundles parameterized, co-located, and never-concatenated into one claim instead of separate facts.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script, not by adding a new script.
  - Evidence says schema and seed changes edit the original init script and never add an update script, matching the claim's method and contrast.
- **PASS** In Continuum Engine, schema changes are made by editing the CREATE statement in Continuum.PostgreSql/Scripts/00_init/.
  - Evidence directs changing the CREATE in Continuum.PostgreSql/Scripts/00_init/, supporting the schema-specific claim.
- **PASS** In Continuum Engine, seed data changes are made by editing the row in Scripts/01_seed/.
  - Evidence directs changing the row in Scripts/01_seed/, supporting the seed-specific claim.
- **PASS** In Continuum Engine, update scripts must never be added.
  - Evidence states 'Never add an update script', exactly the prohibition claimed.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script.
  - Evidence states DbUp journals scripts by name so an existing database does not re-run an edited script, matching the design claim.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script, as described in Continuum.AppHost/README.md.
  - Evidence says to rebuild the dev database to apply an edited script and points to Continuum.AppHost/README.md, matching the claim.
- **PASS** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests.
  - Evidence states the dev database data is disposable and is dropped after extraction tests, matching both parts of the claim.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - Evidence states 'The init scripts alone must always build the current database', exactly as claimed.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - Evidence says existing update scripts get folded in and deleted so the init scripts alone build the database, matching the claim.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - Evidence states 'Temporal workflows are deterministic', exactly as claimed.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Activities, not in Temporal workflows themselves.
  - Evidence states non-determinism is only inside Activities, which the claim correctly contrasts with Temporal workflows.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - Evidence states clients never see Redis keys, only Gateway URLs and attach tokens, matching the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - Evidence states 'Gateways never call inference providers', exactly as claimed.
- **PASS** In Continuum Engine, only Workers execute inference.
  - Evidence states 'Only Workers execute inference', exactly as claimed.
- **PASS** In Continuum Engine, Span-based overloads of CommunityToolkit are preferred.
  - Evidence says 'prefer Span-based overloads' for CommunityToolkit, and the claim preserves the preference strength.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - In the CommunityToolkit bullet the evidence requires zero-copy with no intermediate byte arrays, matching the claim.
- **PASS** In Continuum Engine, code must be benchmarked before assuming performance characteristics.
  - Evidence heads the bullet 'Benchmark before assuming' in the hot-path context, supporting the benchmark-before-assuming rule.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - Evidence requires a BenchmarkDotNet benchmark when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching, matching the claim.
- **FAIL** In Continuum Engine, BenchmarkDotNet benchmarks are written in src/Core/Utilities/Continuum.Benchmarks, and older suites in src/Benchmarks/ move there as they are touched. — not atomic
  - Evidence gives both the Continuum.Benchmarks location and the older src/Benchmarks/ migration, but the claim combines two distinct location/migration assertions into one.
- **PASS** In Continuum Engine benchmarks, [MemoryDiagnoser] and [ShortRunJob] are used to measure allocations empirically.
  - Evidence says to use [MemoryDiagnoser] + [ShortRunJob] to measure allocations empirically, matching the claim.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - Evidence says to commit the benchmark alongside the code so the decision is reproducible, matching the rule and its reason.
- **PASS** In Continuum Engine, numbers are evidence for performance decisions, not gut feel.
  - Evidence states 'Gut feel is not evidence — numbers are', matching the claim that numbers are the evidence.
- **PASS** In Continuum Engine, a parameter must never be fitted on a metric that a weaker setting improves for free.
  - Evidence states 'Never fit a parameter on a metric that a weaker setting improves for free', exactly as claimed.
- **FAIL** In Continuum Engine, fitting on recall alone drives the retrieval threshold until the gate stops firing, because recall rises monotonically as the threshold falls, improving the headline number while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - Evidence describes the monotonic recall effect, gate stopping, and mechanism dying, but the claim reports that behaviour/effect rather than stating a must or must-never rule.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - Evidence says to fit on a balanced objective of recall and correct abstention, matching the claim.
- **PASS** In Continuum Engine, where a mechanism has an invariant, it is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - Evidence says to apply an invariant as an admissibility filter over the parameter grid rather than judging cells by eye, matching the claim.
- **PASS** On 2026-09-21, the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units; as a judgement call it would have been judged wrong.
  - Evidence records the 2026-09-21 rejection of the top-scoring configuration for failing cold-start reachability by 0.08 units, matching the decision claim.
- **PASS** In Continuum Engine, the primary source must be read directly and not summarised.
  - Evidence says 'Read the primary source, do not summarise it', matching the claim's requirement.
- **FAIL** In Continuum Engine, a search summary is not a citation. — wrong kind (should be Definition)
  - Evidence classifies a search summary as not a citation, which defines what counts as a citation rather than stating a must or must-never rule.
- **FAIL** On 2026-09-21, four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after installing pdftotext -layout, the re-read overturned five claims, three about the codebase's own activation spec. — not atomic, wrong kind (should be Status)
  - Evidence gives the initial summary-based work and the later re-read overturning claims, but the claim bundles those two distinct phases and is a historical report, not a choice between alternatives.
- **FAIL** In Continuum Engine, pdftotext is available and should be used; if a paper is not already in docs/research/, curl -sk should be used to fetch it. — not atomic
  - Evidence covers both using pdftotext and fetching with curl -sk when not in docs/research/, but the claim bundles two distinct tool prescriptions into one claim.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary with an explanation, so the recheck list already exists when access arrives.
  - Evidence says to mark unreadable-source claims as secondary and say why so the recheck list exists, matching the rule and its reason.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - Evidence states 'Never quote an example model's settings as an architecture default', exactly as claimed.
- **PASS** ACT-R tutorial models set :rt to −2, :ans to 0.4, and :lf to 0.63, but the architecture defaults are 0.0, nil, and 1.0 respectively.
  - Evidence lists the ACT-R tutorial values for :rt, :ans, and :lf and the corresponding architecture defaults in the same order, matching the definition claim.
- **FAIL** In Continuum Engine, multiple secondary sources repeat ACT-R tutorial numbers as canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Status)
  - Evidence reports that secondary sources repeat tutorial numbers as canonical and the error propagates into fitted constants, a factual report rather than a must or must-never rule.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - Evidence states defaults come from the reference manual or the source, never from a worked example, matching the claim.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - Evidence states 'An evaluation corpus may not contain documents describing the evaluation', exactly as claimed.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in docs/research/memory/ overstated recall by 8 points for an entire session. — not atomic, wrong kind (should be Behaviour)
  - Evidence gives the general gold-scoring/inflation mechanism and a separate specific 8-point docs/research/memory/ example, but the claim bundles both and reports behaviour rather than a rule.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - Evidence states hand-maintained exclusion lists do not work because the contaminating document is written after the list, reporting that failure mode rather than a must or must-never rule.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - Evidence says to enforce in code by failing the run if any corpus section mentions an arm or probe identifier, matching the claim.

**Missed**
- Benchmarks must compare candidate approaches when written for hot or allocation-sensitive code.
- The re-read after installing pdftotext -layout overturned five claims, three of which were about this codebase's own activation spec — already covered in claim 33, but the specific three-about-activation-spec detail is part of that claim; no separate assertion is missing.
- pdftotext -layout was installed on 2026-09-21 after four primary sources had been worked from summaries.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** The Relay uses two transports for ephemeral push notifications.
  - The evidence states two transports for ephemeral push notifications in the Relay section, which supports the claim without adding beyond it.
- **PASS** The Relay's Raw WebSocket transport uses ContinuumWebSocket<T> and is client-agnostic, supporting Go, Rust, and Python.
  - The evidence names ContinuumWebSocket<T> for Raw WebSocket and lists it as client-agnostic for Go, Rust and Python, matching the claim.
- **PASS** The Relay's SignalR transport uses RelayHub and is convenient for .NET and JS clients via hub groups.
  - The evidence names RelayHub for SignalR and describes it as convenient for dotnet and JS via hub groups, matching the claim.
- **PASS** The Relay provides best-effort delivery for its notifications.
  - The evidence states Relay is best-effort, which supports the claim about best-effort notification delivery in context.
- **PASS** In the Relay, durability comes from Redis Streams for replay and Postgres for truth.
  - The evidence states durability comes from Redis Streams for replay and Postgres for truth, matching the claim exactly.
- **PASS** In the Relay, clients are responsible for handling reconnection.
  - The evidence states clients handle reconnection, supporting the claim that clients are responsible for reconnection.

**Missed**
- Both Relay transports broadcast the same RelayEvent.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **FAIL** In Continuum Engine, the single generic WebSocket wrapper lives in Continuum.Sockets. — not standalone
  - The evidence says a single generic wrapper is in Continuum.Sockets, but the claim omits the full ContinuumWebSocket<T> name and refers only to a generic WebSocket wrapper, so it is supported and faithful yet not fully standalone.
- **PASS** In Continuum Engine, ILogger<ContinuumWebSocket<T>> is always the first constructor parameter of ContinuumWebSocket<T>.
  - The evidence states ILogger<ContinuumWebSocket<T>> is always the first constructor parameter, and the claim asserts exactly that order for ContinuumWebSocket<T>, so it is sound.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> uses WebSocketStream for all I/O.
  - The evidence directs using WebSocketStream for all I/O, and the claim asserts ContinuumWebSocket<T> uses WebSocketStream for all I/O, so it is sound.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> never uses manual ArrayPool buffering.
  - The evidence states there is no manual ArrayPool buffering, and the claim asserts ContinuumWebSocket<T> never uses manual ArrayPool buffering, so it is sound.
- **PASS** In Continuum Engine, the state properties of ContinuumWebSocket<T> (IsOpen, IsFaulted, NeedsReconnecting) are derived, not mutated.
  - The evidence says the state properties IsOpen, IsFaulted, and NeedsReconnecting are derived not mutated, and the claim asserts exactly that for ContinuumWebSocket<T>, so it is sound.
- **FAIL** In Continuum Engine, the state properties of ContinuumWebSocket<T> are IsOpen, IsFaulted, and NeedsReconnecting. — wrong kind (should be Design)
  - The evidence lists IsOpen, IsFaulted, and NeedsReconnecting as the state properties, and the claim asserts exactly that list as the parts of ContinuumWebSocket<T>, so it is supported and faithful though its kind is Design rather than a term definition.
- **PASS** In Continuum Engine, the Closed property of ContinuumWebSocket<T> is defined as Task.WhenAny(_readTask, _writeTask).
  - The evidence defines Closed as Task.WhenAny(_readTask, _writeTask), and the claim asserts exactly that definition for ContinuumWebSocket<T>, so it is sound.
- **FAIL** In Continuum Engine, ReconnectAsync(WebSocket) in ContinuumWebSocket<T> swaps the socket and restarts loops, preserving channel references. — not atomic
  - The evidence describes ReconnectAsync swapping the socket, restarting loops, and preserving channel references, but the claim bundles those distinct effects into one assertion, so it is supported and faithful yet not atomic.
- **PASS** In Continuum Engine, ReconnectAsync(WebSocket) preserves channel references when swapping the socket and restarting loops.
  - The evidence states ReconnectAsync preserves channel references while swapping the socket and restarting loops, and the claim asserts that preservation as its main point, so it is sound.
- **PASS** In Continuum Engine, a client-side ContinuumWebSocket<T> requires an explicit connect; there is no auto-connect.
  - The evidence states client-side connect is explicit with no auto-connect, and the claim asserts both the explicit requirement and absence of auto-connect for client-side ContinuumWebSocket<T>, so it is sound.
- **PASS** In Continuum Engine, RelayDisconnectedException signals failure on the client side of ContinuumWebSocket<T>.
  - The evidence states RelayDisconnectedException signals failure on the client side, and the claim asserts exactly that for ContinuumWebSocket<T>, so it is sound.
- **PASS** In Continuum Engine, the server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct).
  - The evidence states server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct), and the claim asserts exactly that mechanism, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine, the debugging rule 'Decompose first, guess never' means that when something isn't working end-to-end, developers should not keep restarting the full system hoping for different output.
  - The evidence states the named rule and the prohibition on repeatedly restarting the full system when end-to-end behaviour fails, matching the claim without added detail.
- **PASS** In Continuum Engine, when something isn't working end-to-end, a developer should write the smallest possible integration test that isolates the suspect layer.
  - The evidence directs writing the smallest possible integration test isolating the suspect layer, and the end-to-end condition is the surrounding context for that instruction.
- **FAIL** In Continuum Engine debugging, a test that finds a bug in 2 seconds is always better than the 47th AppHost restart. — wrong kind (should be Rule)
  - The evidence makes the same comparative claim with the same times and restart count, but this is a justification for the debugging rule rather than a recorded choice between design alternatives.
- **PASS** Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure.
  - The evidence directly states that Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure, matching the claim exactly.
- **FAIL** In Continuum Engine debugging, the integration test harness exists to be used for writing focused tests against failing layers. — unsupported, unfaithful, wrong kind (should be Purpose)
  - The evidence supports that the harness exists and should be used, but the quoted evidence does not itself state the specific purpose of writing focused tests against failing layers, which comes from the following sentence.
- **PASS** In Continuum Engine, when debugging a specific failing layer, a developer should write a focused test against the specific layer that's failing.
  - The evidence directly directs writing a focused test against the specific failing layer, and the claim preserves that action and condition.
- **PASS** In Continuum Engine, the 'Strip the stack' debugging rule means that if the workflow isn't processing, developers should not debug through Console → API → Temporal → Worker.
  - The evidence states the Strip the stack rule and prohibits debugging through the Console to API to Temporal to Worker chain when the workflow is not processing.
- **PASS** In Continuum Engine, if the workflow isn't processing, a developer should connect a TemporalClient directly, start a workflow, signal it, and query it.
  - The evidence lists connecting a TemporalClient directly and starting, signalling, and querying a workflow, which together form the single prescribed diagnostic procedure for the stated condition.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly works, the problem is upstream.
  - The evidence states that if that direct connection works the problem is upstream, and the claim resolves the pronoun to the TemporalClient connection described in the surrounding text.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly doesn't work, the problem is in the workflow.
  - The evidence states that if it does not work the problem is in the workflow, and the claim resolves the pronoun to the direct TemporalClient connection in the surrounding text.
- **FAIL** In Continuum Engine, the 'Strip the stack' debugging rule advocates a binary search approach, not full-stack prayer. — wrong kind (should be Rule)
  - The evidence contrasts binary search with full-stack prayer as the prescribed Strip the stack approach, making this a debugging rule rather than a recorded design decision.

**Missed**
- After writing a focused integration test, run it.
- Read the assertion failure from the focused test.
- Fix the code after reading the assertion failure.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine's Code Style, code follows existing patterns.
  - The evidence says 'Follow existing patterns' and the claim restates that prescription without adding scope or strength.
- **PASS** In Continuum Engine's Code Style, comments are written only when they explain non-obvious behavior.
  - The evidence says 'No comments unless they explain non-obvious behavior' and the claim preserves that condition exactly.
- **PASS** In Continuum Engine's Code Style, primary constructors are used where the codebase already does.
  - The evidence says 'Use primary constructors where the codebase does' and the claim states the same conditional practice.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is used in `Core/` only.
  - The evidence places `ConfigureAwait(false)` in `Core/` only and the claim preserves that exclusive scope.
- **PASS** In Continuum Engine's Code Style, comments are simple, succinct, and written only when needed.
  - The evidence heading describes comments as 'simple, succinct, and only when needed' and the claim restates all three qualifiers.
- **PASS** In Continuum Engine's Code Style, a comment is one line unless one line genuinely will not do.
  - The evidence says 'One line unless one line genuinely will not do' and the claim preserves that exception.
- **PASS** In Continuum Engine's Code Style, a `<summary>` is usually enough for a comment.
  - The evidence says 'A `<summary>` is usually enough' and the claim preserves the qualifier usually.
- **PASS** In Continuum Engine's Code Style, `<remarks>` is used only for a trap that will cost someone an afternoon.
  - The evidence says to reach for `<remarks>` only for a trap that will cost someone an afternoon and the claim preserves that limit.
- **PASS** In Continuum Engine's Code Style, comments never include history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence prohibits history in code and lists the same examples and the claim restates that prohibition.
- **PASS** In Continuum Engine, tracking history is git's job and the journal's job, not the code's.
  - The evidence assigns that history responsibility to git and the journal after prohibiting history in code and the claim states that assignment including the code exclusion.
- **PASS** In Continuum Engine's Code Style, comments never include rationale essays such as restating the design doc, re-arguing a decision, or explaining what a rename touched.
  - The evidence prohibits rationale essays and lists restating the design doc, re-arguing a decision, and explaining a rename and the claim restates those prohibitions.
- **PASS** In Continuum Engine's Code Style, if the reader needs the design doc, the comment links the doc.
  - The evidence says 'Link the doc if the reader needs it' and the claim states the same conditional action.
- **PASS** In Continuum Engine's Code Style, comments describe the trap, not the code; if the line reads plainly, the comment says nothing.
  - The evidence says to comment the trap not the code and to say nothing when the line reads plainly and the claim preserves both parts of that guidance.
- **PASS** In Continuum Engine's Code Style, a comment like `// Redis is the fast path` above a Redis call is considered noise.
  - The evidence calls the Redis example noise and the claim states that same evaluation.
- **PASS** In Continuum Engine's Code Style, eight lines of doc comment on a `const string` is always wrong; comment length must earn itself.
  - The evidence states length must earn itself and that eight lines on a `const string` is always wrong and the claim preserves both parts.
- **PASS** In Continuum Engine's Code Style, if a comment is longer than the thing it describes, the comment is cut or moved to a doc.
  - The evidence says to cut a comment longer than the thing it describes or move it to a doc and the claim states the same remedy.
- **PASS** In Continuum Engine's Code Style, braces are always used and never omitted.
  - The evidence says 'Always use braces - never omit' and the claim preserves that absolute requirement.
- **PASS** In Continuum Engine's Code Style, a single-line if statement is formatted as `if (condition) { statement; }`.
  - The evidence gives the single-line form `if (condition) { statement; }` and the claim reproduces it for if statements.
- **PASS** In Continuum Engine's Code Style, braces in multi-line statements are placed on separate lines.
  - The evidence says multi-line braces go on separate lines and the claim states that placement.
- **PASS** In Continuum Engine's Code Style, `ILogger<T>` is always the first constructor/method parameter.
  - The evidence says `ILogger<T>` is always the first constructor/method parameter and the claim preserves that order and scope.
- **PASS** In Continuum Engine's Code Style, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The evidence places `private static readonly string` fields directly above the first method that uses them and the claim restates that placement.
- **PASS** In Continuum Engine's Code Style, INSERT/UPDATE statements use one column per line for clean diffs.
  - The evidence requires one column per line in INSERT/UPDATE for clean diffs and the claim preserves both the format and its reason.
- **PASS** In Continuum Engine's Code Style, explicit anonymous types are used for Dapper binding, and records/DTOs are never passed directly.
  - The evidence requires explicit anonymous types for Dapper binding and forbids passing records/DTOs directly and the claim preserves both sides.
- **PASS** In Continuum Engine's Code Style, JSONB constructor parameters are named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence specifies `{Property}Json` constructor parameters of type `string?` for Dapper mapping and the claim restates that specification.
- **PASS** In Continuum Engine's Code Style, computed typed JSONB properties deserialize once at construction.
  - The evidence says computed typed properties deserialize once at construction and the claim describes that JSONB mechanism without adding a prescription.
- **PASS** In Continuum Engine's Code Style, JSONB columns are aliased in SQL with the pattern `metadata AS MetadataJson`.
  - The evidence gives the SQL alias `metadata AS MetadataJson` and the claim states it as the JSONB alias pattern.
- **PASS** In Continuum Engine's Code Style, JSONB writes bind back to the column name.
  - The evidence says writes bind back to the column name and the claim restates that binding rule.
- **PASS** In Continuum Engine's Code Style, the repository never touches `System.Text.Json`.
  - The evidence says the repo never touches `System.Text.Json` and the claim preserves that prohibition.
- **PASS** In Continuum Engine's Code Style, cache code is extracted into reusable `static` helpers with `<T>`.
  - The evidence says to extract cache code into reusable `static` helpers with `<T>` and the claim restates that extraction rule.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a read failure returns null.
  - The evidence says best-effort handling uses null on read failure and the claim states that read-failure outcome.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a write failure is swallowed.
  - The evidence says best-effort handling swallows write failure and the claim states that write-failure outcome.
- **PASS** In Continuum Engine's Code Style, cache handling logs warnings on failures.
  - The evidence lists log warnings within the best-effort failure handling and the claim states warnings for failures.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) for its testing.
  - Evidence states xUnit v3 with ValueTask-based IAsyncLifetime and the claim restates that testing stack without addition.
- **PASS** In Continuum Engine, collection-scoped fixtures are shared via ICollectionFixture<T>.
  - Evidence states collection-scoped fixtures via ICollectionFixture<T> and the claim restates the mechanism for Continuum Engine.
- **PASS** In Continuum Engine, t.Run() compound tests are forbidden.
  - Evidence says no t.Run() compound tests and the claim expresses that prohibition as forbidden.
- **PASS** In Continuum Engine, unit tests live with their project.
  - Evidence boldly states unit tests live with their project and the claim restates that placement rule.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder.
  - Evidence states a Continuum.Foo project gets a sibling Continuum.Foo.Tests in the same folder and the claim restates it.
- **PASS** In Continuum Engine, a unit test project's reference graph must be kept as narrow as the project it covers.
  - Evidence instructs keeping the test reference graph as narrow as the covered project and the claim restates that instruction as a requirement.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - Evidence defines the boundary by stating a project pulling in half the solution has stopped being a unit test and the claim restates that classification without a prescription.
- **PASS** Continuum Engine keeps unit test reference graphs narrow because consolidating unit tests caused assembly overreach, where one test project transitively referenced everything and a change anywhere rebuilt and re-ran the lot.
  - Evidence presents deliberate avoidance of consolidation because consolidation caused transitive overreach and rebuilds and the claim restates that choice and reason.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, located at src/Aspire/.
  - Evidence states integration tests live in Continuum.Integration.Tests at src/Aspire/ and the claim restates that placement and location.
- **PASS** Continuum.Integration.Tests has one project, one PlatformFixture, and one Aspire platform boot, so containers start once rather than once per assembly.
  - Evidence states one project, one PlatformFixture, and one Aspire boot so containers start once and the claim restates that single-boot structure and its effect.
- **PASS** Continuum.Integration.Tests uses one PlatformFixture and one Aspire platform boot so that containers start once rather than once per assembly.
  - Evidence gives the single-fixture and single-boot arrangement so containers start once rather than per assembly and the claim states that purpose.
- **PASS** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")].
  - Evidence says to share it via [Collection("Platform")] in the context of the PlatformFixture and the claim names the fixture and sharing mechanism.
- **FAIL** Continuum.Integration.Tests requires Docker. — wrong kind (should be Design)
  - Evidence states Requires Docker for Continuum.Integration.Tests and the claim restates that dependency.
- **PASS** Continuum.Integration.Tests has a folder structure of Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, and Services/.
  - Evidence lists Infrastructure/, Repos/, Clients/, and Services/ as the folder structure and the claim restates that structure.
- **PASS** In Continuum.Integration.Tests, the Infrastructure/ folder contains fixtures, credentials, and null doubles.
  - Evidence lists fixtures, credentials, and null doubles inside Infrastructure/ and the claim restates those contents.
- **PASS** In Continuum Engine, the dividing line between unit tests and integration tests is Docker, not layer.
  - Evidence states the dividing line is Docker not layer and the claim restates that choice of criterion.
- **PASS** In Continuum Engine, a test that needs a live container is an integration test and belongs in the consolidated project (Continuum.Integration.Tests).
  - Evidence states a live-container test is an integration test belonging in the consolidated project and the claim restates that classification and placement with the project name from the section.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - Evidence states a test running on NSubstitute mocks alone belongs next to its project and the claim restates that placement rule.
- **PASS** Continuum.Models.Tests is the exception: it holds every model test, unit and integration, because all model code is one project.
  - Evidence presents Continuum.Models.Tests as an exception holding all model tests because model code is one project and the claim restates that exception and reason.
- **PASS** Continuum.Models.Tests store tests need only Postgres, so they run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection.
  - Evidence states store tests need only Postgres and run on the shared PostgresFixture in their ModelStore collection and the claim restates that arrangement.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - Evidence states host or Temporal tests including extraction and agent end-to-end tests still belong in Continuum.Integration.Tests and the claim restates that placement.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - Evidence states a model-needing test loads nothing itself under LOCAL_LLM U13 and the claim restates that prohibition.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded and calls Assert.Skip naming the profile to load when the model isn't loaded.
  - Evidence states the test checks loading and calls Assert.Skip naming the profile when unloaded and the claim restates that behaviour.
- **FAIL** In Continuum Engine, a model-needing test must skip when the model isn't loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Rule)
  - Evidence states the Assert.Skip behaviour and explains LM Studio would otherwise silently pass with the wrong model and the claim restates the skip requirement with that reason.

