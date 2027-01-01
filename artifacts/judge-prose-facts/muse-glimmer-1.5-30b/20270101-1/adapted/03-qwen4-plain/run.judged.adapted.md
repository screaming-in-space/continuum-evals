# Judgement — 1

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The evidence states Asimov's laws are action-directing and that a robot must act to prevent harm, which is exactly what the claim asserts.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it, which is exactly what a memory store must not become.
  - The evidence says that framing invites a deciding-for-you system that a memory store must not become, matching the claim's rule and reason.
- **PASS** The Hippocratic model fits the Context Store's laws better than Asimov's laws.
  - In context the evidence says the Hippocratic model fits better than the preceding Asimov model for the four laws, which the claim makes explicit.
- **PASS** Primum non nocere is a restraint.
  - The evidence directly states that primum non nocere is a restraint, which the claim reproduces.
- **PASS** The four laws of the Context Store are restraints, just as primum non nocere is a restraint.
  - The evidence states restraint is what these four are as well as what primum non nocere is, supporting the claim's parallel characterization.
- **FAIL** None of the four laws of the Context Store tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - The evidence says none of the laws tells the store to pursue truth, promote good claims, or suppress bad ones, matching the claim.
- **PASS** Every one of the four laws of the Context Store is a prohibition.
  - The evidence directly states every one is a prohibition, which the claim restates for the four laws.
- **PASS** The four laws of the Context Store express a single obligation: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The section presents the slogan as the single obligation behind the four laws and the claim reproduces its three imperatives.
- **FAIL** The Context Store must not be destroyed. — unsupported, unfaithful
  - The evidence says do not destroy it where it refers to information, not that the Context Store itself must not be destroyed, so the claim changes the subject.
- **PASS** The Context Store must not make information unreachable.
  - The evidence says do not make it unreachable where it refers to information, supporting the claim that the store must not make information unreachable.
- **PASS** The Context Store must not let information go unchallengeable.
  - The evidence says do not let it go unchallengeable where it refers to information, supporting the claim that the store must not let information go unchallengeable.
- **PASS** The Context Store must not obscure where information came from.
  - The evidence says do not obscure where it came from where it refers to information, supporting the claim that the store must not obscure where information came from.
- **PASS** The four laws of the Context Store address the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - The evidence says the four laws apply that obligation to deletion, burial, silencing, and laundering, which the claim lists as the four loss ways.
- **FAIL** A store that only ever refrains is one that can be corrected. — wrong kind (should be Behaviour)
  - The evidence directly states a store that only ever refrains can be corrected, matching the claim.
- **FAIL** A store that acts on its own judgement of what is true is one that has to be right. — wrong kind (should be Behaviour)
  - The evidence directly states a store acting on its own judgement of truth has to be right, matching the claim.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence states an earlier draft said simply first, lose nothing, which the claim restates for the Context Store laws.
- **FAIL** The earlier draft's principle "first, lose nothing" was abandoned because it is unachievable, and unachievable principles get quietly abandoned — the failure mode described under "The honest problem with spirit clauses." — unsupported, unfaithful, not atomic, wrong kind (should be Status)
  - The evidence calls that principle unachievable and says unachievable principles get quietly abandoned generally, but does not state this draft was abandoned because of it, so the claim overstates the history and bundles a specific event with a general tendency.
- **FAIL** The Context Store loses things constantly and by necessity. — wrong kind (should be Behaviour)
  - The evidence states this system loses things constantly and by necessity, which the claim restates for the Context Store.
- **PASS** The Context Store loses information through context budgets forcing omission, retention windows pruning events, and erasure requests destroying rows.
  - The evidence lists context budgets forcing omission, retention windows pruning events, and erasure requests destroying rows as loss mechanisms, matching the claim.
- **FAIL** A principle that context budgets, retention windows, and erasure requests all violate is a principle nobody can act on. — wrong kind (should be Definition)
  - The evidence says a principle that those mechanisms all violate is one nobody can act on, which the claim expands with the three mechanisms.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence directly states primum non nocere is not a prohibition on harm, matching the claim.
- **FAIL** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm. — not atomic, wrong kind (should be Definition)
  - The evidence gives surgeons cutting people open as the illustration following the statement that primum non nocere is not a prohibition on harm, but the claim bundles that medical fact with the interpretive conclusion.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence directly defines it as a priority ordering and thumb on the scale against intervention, not a ban, matching the claim.
- **FAIL** The four laws of the Context Store should be read as strong prohibitions with a defined resolution when they collide. — wrong kind (should be Rule)
  - The evidence says the four laws should be read as strong prohibitions with a defined resolution when they collide, matching the claim's interpretive rule.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - The evidence says do no harm gives no guidance when every option harms and there is no null action, matching the claim and omitting only the most-needed qualifier.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The section defines trolley situations as those where every option harms with no null action and states this system has trolley cases, which the claim combines.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **PASS** Law Zero of the Context Store states: do not misrepresent what you hold.
  - The heading and quoted prohibition identify Law Zero as the 'do not misrepresent' rule, so the claim is sound.
- **PASS** Law Zero was stated as "be truthful" in an earlier draft of the Context Store laws.
  - The evidence states Law Zero was stated as 'be truthful' in an earlier draft, matching the claim's historical wording.
- **PASS** The earlier "be truthful" version of Law Zero was unusable.
  - The evidence says that version was unusable, and the claim asserts only that unusability without adding a reason.
- **PASS** Four mechanical prohibitions are not enough for the Context Store, because rules govern only the cases they reach.
  - The evidence says four mechanical prohibitions are not enough because rules govern only the cases they reach, matching the claim including its reason.
- **FAIL** Everything beyond the rules in the Context Store is discretion, and discretion is where a system is actually shaped. — not atomic
  - Although the evidence supports both clauses, the claim joins a definition of discretion with a separate claim about where systems are shaped, so it is not atomic.
- **PASS** A Context Store can satisfy all four laws and still be dishonest.
  - The evidence states a store can satisfy all four laws and still be dishonest, exactly as claimed.
- **PASS** A Context Store can satisfy the "nothing deleted" letter of the Context Store laws but violate the spirit by ordering results so the inconvenient thing is never seen.
  - The table row shows 'Nothing deleted' paired with ordering so the inconvenient thing is never seen, supporting the example as claimed.
- **PASS** A Context Store can satisfy the "everything reachable" letter of the Context Store laws but violate the spirit by making something reachable only by a path so obscure nobody walks it.
  - The table row shows 'Everything reachable' paired with a path so obscure nobody walks it, supporting the example as claimed.
- **PASS** A Context Store can satisfy the "contradiction surfaced" letter of the Context Store laws but violate the spirit by surfacing a contradiction with one side framed as fringe.
  - The table row shows 'Contradiction surfaced' paired with one side framed as fringe, supporting the example as claimed.
- **PASS** A Context Store can satisfy the "full provenance provided" letter of the Context Store laws but violate the spirit by providing provenance in a form nobody can read.
  - The table row shows 'Full provenance provided' paired with a form nobody can read, supporting the example as claimed.
- **PASS** Satisfying the letter of the Context Store laws while violating the spirit is called malicious compliance.
  - The preceding letter-versus-spirit examples are identified as malicious compliance, supporting the definition given in the claim.
- **PASS** A rules-only system invites malicious compliance.
  - The evidence explicitly says a rules-only system invites it after identifying malicious compliance, matching the claim.
- **PASS** Law Zero of the Context Store forbids malicious compliance.
  - The evidence says Law Zero forbids it in the sentence following the malicious-compliance identification, supporting the claim as expanded.

**Missed**
- The earlier 'be truthful' version was unusable because of the difficulty with spirit clauses.
- The insufficiency of the four mechanical prohibitions is not because they are incomplete.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** Principles like "Be truthful" and "Do no evil" are unusable as written not because they are vague but because they are levers whose force depends on who defines the words. — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The quoted evidence shows the principles are levers but does not state that their force depends on who defines the words, so the claim adds a second assertion beyond the quote.
- **FAIL** The force of principles like "Be truthful" depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — not atomic
  - The evidence states both the dependency on the definer and that redefining is cheaper than changing code, but those are two distinct assertions rather than one answer.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making compliance unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence states that a spirit clause launders the current definition and makes Law Zero compliance unfalsifiable when the audited party controls the definition, matching the claim.
- **FAIL** "Don't be evil" failed not when it was removed but for years before that, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The evidence states that Don't be evil failed for years before removal while meaning whatever its author said, matching the claim's historical report.
- **FAIL** When a definition closes on itself — good is what we do, and we do good — the principle is not merely weak but actively providing cover. — wrong kind (should be Behaviour)
  - The evidence states that a self-closing definition makes a principle not merely weak but actively providing cover, matching the claim.
- **PASS** Law Zero is deliberately not a claim about truth or goodness.
  - The evidence states that Law Zero is deliberately not a claim about truth or goodness, matching the claim.
- **PASS** Law Zero is a correspondence property: it asks whether what the system shows matches what the system holds.
  - The evidence defines Law Zero as a correspondence property asking whether what the system shows matches what the system holds, matching the claim.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides — what the system shows and what the system holds — are inspectable.
  - The evidence states that the property is much harder to redefine because both sides are inspectable, and the claim identifies those sides from the preceding definition without adding a new assertion.
- **FAIL** In the Context Store, if the store holds a claim with one corroborating author and thin activation and the interface presents it as settled, that is a misrepresentation regardless of whether the claim is true or whether anyone agrees on what "truth" means. — wrong kind (should be Definition)
  - The evidence gives the thin-claim example as misrepresentation regardless of truth or agreement on truth, matching the claim as a definition of misrepresentation rather than a directive.
- **PASS** Under Law Zero, nobody has to adjudicate the world to adjudicate the mismatch between what the system shows and what the system holds.
  - The evidence states that nobody has to adjudicate the world to adjudicate the mismatch, and the claim keeps the Law Zero context and identifies the mismatch from the definition.
- **PASS** Law Zero's narrowing costs reach and buys teeth.
  - The evidence states that the narrowing costs reach and buys teeth, matching the claim's single trade-off statement.
- **FAIL** Law Zero says nothing about whether the store's contents are good. — wrong kind (should be Definition)
  - The evidence states that Law Zero says nothing about whether the store's contents are good, which defines its scope rather than imposing a prohibition.
- **PASS** Law Zero says only that the store may not lie about itself.
  - The evidence states that Law Zero says only that the store may not lie about itself, matching the claim as a prohibition.
- **PASS** The Context Store must never present a thin retrieval as a confident one.
  - The evidence prohibits presenting a thin retrieval as a confident one, which the claim faithfully restates as a must-never rule for the Context Store.
- **PASS** The Context Store must never smooth away uncertainty because the interface looks better without it.
  - The evidence prohibits smoothing away uncertainty because the interface looks better without it, which the claim restates with its reason as a must-never rule.
- **PASS** The Context Store should say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The evidence instructs saying I do not recall anything relevant rather than filling with the least-irrelevant thing, and the claim's weaker should formulation still follows from it.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence states that a system that cannot express ignorance will confabulate, matching the claim as a statement of what such a system does.
- **PASS** The Context Store must show the reasoning when asked, including when the reasoning is unflattering.
  - The evidence instructs showing the reasoning when asked including when it is unflattering, which the claim restates as a must rule for the Context Store.
- **PASS** The Context Store must never imply more corroboration, more authority, or more currency than the record supports.
  - The evidence prohibits implying more corroboration, authority, or currency than the record supports, which the claim restates as a must-never rule.
- **FAIL** Under Law Zero, a store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The evidence states that a store can be wrong about the world and still be truthful, which defines truthfulness under Law Zero rather than imposing a prohibition.
- **FAIL** Under Law Zero, a store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The evidence states that a store cannot be truthful while misrepresenting what it holds, which defines the truthfulness condition rather than issuing a directive.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **PASS** The Third Law as first drafted covered only contradiction, and that was not enough because it failed to distinguish between consensus and unexamined claims.
  - The evidence states the first draft covered only contradiction and was not enough, and the following context shows the failure was distinguishing consensus from unexamined, so the claim is sound.
- **PASS** In the Context Store, a consensus claim is one from several independent authors, grounded in sources, and exercised in use.
  - The evidence defines consensus as several independent authors, grounded in sources, and exercised in use, exactly as the claim asserts.
- **PASS** In the Context Store, an unexamined claim is one that one person said once and nobody ever checked.
  - The evidence defines unexamined as one person saying it once and nobody ever checking, exactly as the claim asserts.
- **PASS** Consensus and unexamined claims are opposite epistemic situations that are indistinguishable if the only thing surfaced is conflict.
  - The evidence states those cases are opposite epistemic situations and indistinguishable when only conflict is surfaced, exactly as the claim asserts.
- **PASS** A Context Store that only flags disagreement confuses absence of evidence with evidence of absence, reliably presenting an unexamined claim as if it were a consensus.
  - The evidence states a store flagging only disagreement will reliably present the second, unexamined case as the first, consensus case through the absence of evidence confusion, exactly as the claim asserts.
- **PASS** R7 requires that concreteness is reported, not assumed.
  - The evidence gives the heading R7 — Concreteness is reported, not assumed, exactly as the claim asserts.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, never exercised.
  - The evidence states every result carries the listed deficits ungrounded, uncorroborated, currency unassessed, and never exercised, exactly as the claim asserts.
- **FAIL** Under R7, the deficits on a result are meant to serve as disclosure, not as a score to be optimised. — wrong kind (should be Purpose)
  - The evidence states the deficits are disclosure rather than a score to be optimised, exactly as the claim asserts for deficits under R7.
- **PASS** R7 is not an additional feature bolted onto Law Zero; it is Law Zero itself.
  - The evidence states R7 is not an additional feature bolted onto Law Zero but is Law Zero itself, exactly as the claim asserts.
- **PASS** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit of the store forbids.
  - The evidence states presenting a thin unexamined claim with corroborated confidence misrepresents what the store holds and is forbidden by the spirit, exactly as the claim asserts.
- **PASS** Covering contradiction alone was an under-implementation of a rule already stated in the Context Store.
  - The evidence states covering contradiction alone was an under-implementation of a rule already stated, exactly as the claim asserts in the Context Store context.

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
  - The evidence says without this there is no way to audit whether the first three held, and the claim expands this to the two stated requirements and identifies those as the Context Store laws, so it is sound.
- **PASS** In the Context Store, the context_lineage table records who, where, how and when, and is append-only.
  - The evidence says context_lineage records who, where, how and when and is append-only, and the claim restates those properties for the Context Store, so it is sound.
- **PASS** The Fourth Law of the Context Store is enforced by context_lineage recording who, where, how and when in an append-only fashion, defined in 012_create-context-lineage.sql.
  - The evidence row lists context_lineage under Enforced by and 012_create-context-lineage.sql under Where, and the claim restates that enforcement and location, so it is sound.
- **PASS** The Fourth Law of the Context Store allows no anonymous path: every write produces a lineage row.
  - The evidence states there is no anonymous path and every write produces a lineage row, and the claim restates both as a Fourth Law rule, so it is sound.
- **PASS** In the Context Store, the no-anonymous-path rule is enforced by ReplaceSourceAsync and CreateLineageAsync.
  - The evidence lists ReplaceSourceAsync and CreateLineageAsync as the Where for the no-anonymous-path statement, and the claim identifies them as the enforcing implementation, so it is sound.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The evidence states ActivationTrace returns the full decomposition for every candidate scored, and the claim restates that behaviour, so it is sound.
- **PASS** The Fourth Law's requirement for explainable retrieval decisions is enforced by ActivationTrace returning the full decomposition for every candidate scored, as documented in 04_ACTIVATION.
  - The evidence lists ActivationTrace returning the full decomposition for every candidate scored under Enforced by and 04_ACTIVATION under Where for the Fourth Law, and the claim links that mechanism to explainable retrieval decisions, so it is sound.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The evidence states why something was not retrieved is answerable, not just why it was, and the claim restates that contrast, so it is sound.
- **FAIL** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded are used to explain why something was not retrieved. — unsupported, unfaithful
  - The evidence lists ActivationTrace.Retrieved and ValidityExcluded jointly as the Where for answerability about both retrieved and not retrieved cases, while the claim asserts both explain why something was not retrieved, so the Retrieved attribution is unsupported.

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

- **PASS** The name "ethics linter" is the wrong name for the Tier 2 tool because it implies the tool encodes morality, which would give whoever controls that encoding authority over what counts as moral.
  - The section declares 'ethics linter' wrong and immediately explains that claiming to encode morality lets whoever controls the encoding define morality, matching the claim's decision and reason.
- **FAIL** If the Tier 2 tool claims to encode morality, whoever controls that encoding controls what counts as moral, turning the redefinition attack into a shipped NuGet package with the authority of a build error. — wrong kind (should be Decision)
  - The evidence gives the control consequence and NuGet/build-error form that the claim faithfully paraphrases, and it contains no must or must-never prescription.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The evidence states that a linter does not determine correctness but detects patterns known to precede defects, exactly as the claim defines it.
- **PASS** The linter approach is better suited for Tier 2 because a linter does not determine correctness but detects patterns known to precede defects, which is a more appropriate epistemic posture.
  - The section says the linter approach is better suited because it detects defect-preceding patterns rather than determining correctness and calls that the right epistemic posture, matching the claim.
- **PASS** A linter's pattern detection is heuristic, false-positive-prone, and suppressible.
  - The fragment immediately following the linter-detection sentence gives heuristic, false-positive-prone and suppressible as its attributes, matching the claim.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The evidence describes linter behaviour as never saying code is good and only flagging a smell, with no prescription, so it is behaviour rather than a rule.
- **PASS** The linter's epistemic posture of never saying code is good and only flagging that something smells is the right posture for the Tier 2 tool.
  - The preceding sentence defines the posture as never saying code is good and only flagging a smell and the next sentence calls it exactly the right posture here, matching the claim.
- **PASS** Continuum.Analyzers checks Law violations rather than virtue.
  - The evidence introduces Continuum.Analyzers as checking Law violations rather than virtue, matching the claim's design specification.
- **PASS** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, enforcing Law First.
  - The table row gives CTX0001 as detecting DELETE against continuum.context_* outside the cascade for Law First, matching the claim.
- **FAIL** Diagnostic CTX0002 detects an UPDATE against the context_lineage table, which is append-only, enforcing Law First. — not atomic
  - The row gives CTX0002 as detecting UPDATE against context_lineage for Law First and also states that the table is append-only, so the claim bundles detection with a separate table property.
- **FAIL** The context_lineage table is append-only. — wrong kind (should be Design)
  - The row states that context_lineage is append-only, matching the claim's assertion about the table's structural constraint rather than a prescription.
- **PASS** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, enforcing Law First.
  - The row gives CTX0003 as detecting a decayed or computed activation value written to a column for Law First, matching the claim.
- **PASS** Diagnostic CTX0004 detects activation computed without a floor term, enforcing Law Second.
  - The row gives CTX0004 as detecting activation computed without a floor term for Law Second, matching the claim.
- **PASS** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern, enforcing Law Second.
  - The row gives CTX0005 as detecting candidate filtering before scoring, described as the cascade anti-pattern, for Law Second, matching the claim.
- **PASS** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, enforcing Law Third and Law Zero.
  - The row gives CTX0006 as detecting a RecallResult consumed for .Included alone with disclosure fields discarded for Third / Zero, matching the claim.
- **PASS** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, enforcing Law Third.
  - The row gives CTX0007 as detecting rendering an entry without its ConcretenessDeficit flags for Law Third, matching the claim.
- **PASS** Diagnostic CTX0008 detects a write path producing no lineage row, enforcing Law Fourth.
  - The row gives CTX0008 as detecting a write path producing no lineage row for Law Fourth, matching the claim.
- **PASS** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically, because the disclosure existing does nothing if every caller drops it on the floor.
  - The evidence states CTX0006 is closest to catching a Law Zero violation mechanically and gives the dropped-disclosure reason, matching the claim.
- **PASS** A disclosure existing does nothing if every caller drops it on the floor, so the mere existence of a disclosure does not guarantee Law Zero compliance.
  - The evidence states that an existing disclosure does nothing if every caller drops it in the Law Zero context, supporting the claim that existence alone does not guarantee compliance.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In Continuum Engine, which parties are currently hard to tamper with is a changing answer.
  - The evidence says the answer about hard-to-tamper parties is changing and the claim preserves that current changing status without adding a specific party.
- **PASS** Today in Continuum Engine, the reasoner is a partial check.
  - The evidence states today the reasoner is a partial check and the claim repeats that today-qualified status exactly.
- **FAIL** In Continuum Engine, a hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Status)
  - The evidence states a hosted frontier model cannot be silently modified by the operator, which is a current tamper-resistance fact rather than a prescription, and the claim preserves that fact.
- **PASS** In Continuum Engine, if the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence gives the captured-store but uncaptured-model condition and the two model responses, and the claim preserves both responses and the condition.
- **PASS** In Continuum Engine, the separation of powers between the store and the model is genuine, if accidental.
  - The evidence calls the separation genuine if accidental and the claim resolves the implied store-model separation while keeping both qualifiers.
- **PASS** The reasoner's role as a partial check in Continuum Engine is temporary.
  - The evidence says it is temporary in the context of the reasoner partial check and the claim names that role and preserves temporariness.
- **PASS** In Continuum Engine, local models are already viable for the reasoner role and will only get easier to run well.
  - The evidence says local models are already viable here and will get easier to run well and the claim preserves both parts and the reasoner context.
- **PASS** In Continuum Engine, LM Studio is the default provider for the reasoner.
  - The evidence parenthetically identifies LM Studio as the default provider in the local-model context and the claim names that provider and role.
- **FAIL** In Continuum Engine, a locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command, at which point the operator controls both the record and the reasoner and the separation is gone. — wrong kind (should be Behaviour)
  - The evidence lists fine-tuning, system-prompting and weight-editing to confabulate and the resulting loss of separation, which describes local-model behaviour rather than a design prescription, and the claim preserves those elements.
- **PASS** In Continuum Engine, no safeguard may depend on model behaviour.
  - The evidence states no safeguard may depend on model behaviour and the claim preserves that prohibition exactly.
- **FAIL** In Continuum Engine, if enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence states enforcement leaning on the LLM noticing evaporates exactly when needed, which is a conditional consequence rather than a prescription, and the claim preserves that consequence.
- **PASS** In Continuum Engine, the strongest argument for keeping the Four Laws mechanical and in the data layer is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The evidence in context attributes the strongest argument to the evaporation of LLM-noticing enforcement and the claim preserves that reason for keeping the Four Laws mechanical and in the data layer.
- **PASS** In Continuum Engine, the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make is that enforcement leaning on the LLM evaporates exactly when it is needed.
  - The evidence in context attributes the strongest argument to the evaporation of LLM-noticing enforcement and the claim preserves that reason for Law Zero as a correspondence property rather than a model judgement.
- **PASS** In Continuum Engine, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence chooses tamper-evidence over incorruptibility as the durable defence and the claim preserves that choice between alternatives.
- **PASS** In Continuum Engine, the two tamper-evidence mechanisms are not yet built.
  - The evidence says two mechanisms, neither built, and the claim preserves the not-yet-built status of both mechanisms.
- **PASS** In Continuum Engine, one of the two tamper-evidence mechanisms is hash-chained lineage.
  - The evidence introduces hash-chained lineage as a bullet under the two mechanisms and the claim preserves its status as one of those mechanisms.
- **PASS** In Continuum Engine, each context_lineage row carries a hash of its predecessor.
  - The evidence specifies each context_lineage row carries a hash of its predecessor and the claim preserves that design specification.
- **PASS** In Continuum Engine, retroactive edits stop being silent under hash-chained lineage because the chain breaks.
  - The evidence says retroactive edits stop being silent because the chain breaks and the claim preserves that behaviour and its reason under hash-chained lineage.
- **FAIL** In Continuum Engine, an operator can still change the audit under hash-chained lineage, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence says an operator can still change the audit but not invisibly, which is what the mechanism permits and blocks rather than a prescription, and the claim preserves that distinction.
- **PASS** In Continuum Engine, the other tamper-evidence mechanism is model identity as provenance.
  - The evidence introduces model identity as provenance as the second mechanism bullet and the claim preserves it as the other tamper-evidence mechanism.
- **PASS** In Continuum Engine, AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence says AuthorKind should record which model and version asserted a claim not merely an agent and the claim preserves that should requirement and contrast.
- **PASS** In Continuum Engine, a model swap or fine-tune becomes a visible discontinuity under model identity as provenance, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence says a model swap or fine-tune becomes a visible discontinuity and before-and-after assertions stay distinguishable, and the claim preserves both effects.
- **PASS** In Continuum Engine, both tamper-evidence mechanisms are cheap additions to context_lineage.
  - The evidence says both mechanisms are cheap additions to context_lineage and the claim preserves that design placement and cheapness.
- **PASS** In Continuum Engine, context_lineage is already append-only.
  - The evidence says context_lineage is already append-only and the claim preserves that already-qualified current status.
- **FAIL** In Continuum Engine, neither tamper-evidence mechanism prevents capture; both make capture legible afterwards. — wrong kind (should be Behaviour)
  - The evidence says neither mechanism prevents capture but both make it legible afterwards, which describes their behaviour rather than their structure, and the claim preserves both parts.
- **PASS** In Continuum Engine, making capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence identifies legibility afterwards as the only defence category surviving an operator adversary and the claim preserves that exclusive choice.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** In the Context Store, when two laws conflict, the lower-numbered law wins.
  - The evidence states that where two laws conflict the lower number wins, and the claim asserts exactly that precedence for the Context Store.
- **FAIL** The lower-number-wins rule handles ordering between conflicting laws of the Context Store. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts that this handles ordering, which the quoted sentence does not state.
- **FAIL** The lower-number-wins rule does not handle cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence only states that the lower number wins, while the claim asserts a limitation concerning options that all violate something and refusing to choose, which is not in the quote.
- **FAIL** The harder shape of conflict in the Context Store is cases where every available option violates something, and refusing to choose is itself a choice with consequences. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim defines the harder shape as all-violating options and refusing as a choice, which is not in the quote.
- **FAIL** Restraint-only ethics have nothing to say about cases where every available option violates something and refusing to choose is itself a choice with consequences. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence only states that the lower number wins, while the claim asserts restraint-only ethics have nothing to say about all-violating cases, which is not in the quote.
- **FAIL** "Do no harm" fails in cases where every option violates something because it assumes a null action exists. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts do-no-harm fails because it assumes a null action, which is not in the quote.
- **FAIL** The trolley problem is the standing counterexample to "do no harm". — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts the trolley problem is the standing counterexample to do no harm, which is not in the quote.
- **FAIL** The Context Store has genuine trolley cases — not hypotheticals, but paths that execute on every request. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts genuine trolley cases executing on every request, which is not in the quote.
- **FAIL** The context budget trolley case is that including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — unsupported, unfaithful, not atomic
  - The evidence only states that the lower number wins, while the claim defines the context-budget case with both its lever and its no-null-action consequence, which are not in the quote and make the claim non-atomic.
- **FAIL** For the context budget, there is no null action because injecting nothing is also a choice, and usually the worse one. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence only states that the lower number wins, while the claim asserts there is no null action for the context budget because injecting nothing is a usually worse choice, which is not in the quote.
- **FAIL** The retention window trolley case is that pruning old reference events destroys record, while unbounded growth makes the store unusable, which loses everything. — unsupported, unfaithful, not atomic
  - The evidence only states that the lower number wins, while the claim defines the retention-window case with both its lever and its unbounded-growth consequence, which are not in the quote and make the claim non-atomic.
- **FAIL** For the retention window, there is no null action because unbounded growth makes the store unusable, which loses everything. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence only states that the lower number wins, while the claim asserts there is no null action for retention because unbounded growth makes the store unusable, which is not in the quote.
- **FAIL** The erasure request trolley case is that honouring it destroys the record, while refusing it harms the person, and retaining by default is a decision, not neutrality. — unsupported, unfaithful, not atomic
  - The evidence only states that the lower number wins, while the claim defines the erasure case with its lever and its refusing and retaining consequences, which are not in the quote and make the claim non-atomic.
- **FAIL** For an erasure request, there is no null action because refusing harms the person and retaining by default is a decision, not neutrality. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence only states that the lower number wins, while the claim asserts there is no null action for erasure because refusing harms the person and retaining is a decision, which is not in the quote.
- **FAIL** The contested claim under budget trolley case is that surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — unsupported, unfaithful, not atomic
  - The evidence only states that the lower number wins, while the claim defines the contested-claim case with both its lever and its omitting-both consequence, which are not in the quote and make the claim non-atomic.
- **FAIL** For a contested claim under budget, there is no null action because omitting both sides also removes the disagreement from view. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence only states that the lower number wins, while the claim asserts there is no null action for contested claims because omitting both removes the disagreement, which is not in the quote.
- **FAIL** The retrieval noise (ε) trolley case is that accepting occasional retrieval failure is the lever, and determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported, unfaithful, not atomic
  - The evidence only states that the lower number wins, while the claim defines the retrieval-noise case with both its lever and its determinism-bias consequence, which are not in the quote and make the claim non-atomic.
- **FAIL** For retrieval noise (ε), there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10). — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence only states that the lower number wins, while the claim asserts there is no null action for retrieval noise because determinism entrenches ranking bias, which is not in the quote.
- **FAIL** In the Context Store, assembly is structurally a trolley problem. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts assembly is structurally a trolley problem, which is not in the quote.
- **FAIL** In the Context Store, assembly is structurally a trolley problem because every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — unsupported, unfaithful, not atomic, wrong kind (should be Definition)
  - The evidence only states that the lower number wins, while the claim asserts assembly is a trolley problem because contexts decide omissions and omission is the harm the Second Law prevents, which are not in the quote and make the claim non-atomic.
- **FAIL** In the Context Store, every context is a decision about what to omit. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts every context is a decision about what to omit, which is not in the quote.
- **FAIL** In the Context Store, omission is the exact harm the Second Law exists to prevent. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts omission is the harm the Second Law exists to prevent, which is not in the quote.
- **FAIL** The laws of the Context Store are in tension with the operational reality of the system on every single request. — unsupported, unfaithful
  - The evidence only states that the lower number wins, while the claim asserts the laws are in tension with operational reality on every request, which is not in the quote.
- **FAIL** Pretending the tension between the Context Store's laws and operational reality does not exist would make the laws decorative. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence only states that the lower number wins, while the claim asserts pretending the tension does not exist would make the laws decorative, which is not in the quote.
- **FAIL** Restraint-only ethics have nothing to say about the context store's trolley cases. — wrong kind (should be Behaviour)
  - The evidence states restraint-only ethics have nothing to say there, and the claim applies that same statement to the context store's trolley cases, although this describes a limitation rather than defining a term.
- **PASS** The 'do no harm' principle assumes that a null action exists.
  - The evidence states do no harm assumes a null action exists, and the claim asserts exactly that assumption.
- **PASS** In the context store, the trolley problem is the standing counterexample to the assumption that a null action exists.
  - The evidence states the trolley problem is the standing counterexample, and the claim identifies that counterexample with the null-action assumption in the context-store system.
- **PASS** The context store has genuine trolley cases — not hypotheticals, but paths that execute on every request.
  - The evidence states this system has genuine trolley cases rather than hypotheticals that execute on every request, and the claim asserts exactly that.
- **PASS** In the context budget trolley case, the lever is that including entry A means excluding entry B.
  - The evidence row states including entry A means excluding entry B for the context budget, and the claim asserts exactly that lever.
- **PASS** In the context budget trolley case, there is no null action because injecting nothing is also a choice, and usually the worse one.
  - The evidence row states injecting nothing is also a choice and usually the worse one, and the claim asserts exactly that as the reason there is no null action.
- **PASS** In the retention window trolley case, the lever is that pruning old reference events destroys the record.
  - The evidence row states pruning old reference events destroys record for the retention window, and the claim asserts exactly that lever.
- **PASS** In the retention window trolley case, there is no null action because unbounded growth makes the store unusable, which loses everything.
  - The evidence row states unbounded growth makes the store unusable and loses everything, and the claim asserts exactly that as the reason there is no null action.
- **PASS** In the erasure request trolley case, the lever is that honouring an erasure request destroys the record.
  - The evidence row states honouring an erasure request destroys the record, and the claim asserts exactly that lever.
- **PASS** In the erasure request trolley case, there is no null action because refusing an erasure request harms the person, and retaining by default is a decision, not neutrality.
  - The evidence row states refusing harms the person and retaining by default is a decision not neutrality, and the claim asserts exactly that as the reason there is no null action.
- **PASS** In the contested-claim-under-budget trolley case, the lever is that surfacing one side may be worse than surfacing neither.
  - The evidence row states surfacing one side may be worse than surfacing neither, and the claim asserts exactly that lever.
- **PASS** In the contested-claim-under-budget trolley case, there is no null action because omitting both sides also removes the disagreement from view.
  - The evidence row states omitting both also removes the disagreement from view, and the claim asserts exactly that as the reason there is no null action.
- **PASS** In the retrieval-noise (ε) trolley case, the lever is accepting occasional retrieval failure.
  - The evidence row states the retrieval-noise lever is accepting occasional retrieval failure, and the claim asserts exactly that.
- **PASS** In the retrieval-noise (ε) trolley case, there is no null action because determinism entrenches the ranking's own bias (RECALL_AND_ACTIVATION §10).
  - The evidence row states determinism entrenches the ranking's own bias, and the claim asserts exactly that as the reason there is no null action.
- **PASS** In the context store, assembly is structurally a trolley problem.
  - The evidence states assembly is structurally a trolley problem, and the claim asserts exactly that.
- **PASS** In the context store, every context is a decision about what to omit.
  - The evidence states every context is a decision about what to omit, and the claim asserts exactly that.
- **FAIL** In the context store, omission is the exact harm the Second Law exists to prevent. — wrong kind (should be Purpose)
  - The evidence states omission is the exact harm the Second Law exists to prevent, and the claim asserts exactly that although it states the Second Law's purpose rather than defining a term.
- **PASS** The context store's laws are in tension with the operational reality of the system on every single request.
  - The evidence states the laws are in tension with operational reality on every single request, and the claim asserts exactly that.
- **FAIL** If the tension between the context store's laws and operational reality were ignored, the laws would become decorative. — wrong kind (should be Behaviour)
  - The evidence states pretending otherwise would make the laws decorative, and the claim paraphrases that as ignoring the tension making them decorative, although this describes an effect rather than a decision.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, the Design Principles should be applied with judgment.
  - The evidence gives the instruction to apply judgment and the claim restates that instruction for the Design Principles without adding a condition or strength.
- **PASS** The Continuum Engine Design Principles describe why, and are meant to be used to reason about novel situations.
  - The evidence gives both that the principles describe why and that they are to be used to reason about novel situations, which the claim states as a single purpose.
- **PASS** In Continuum Engine, the 'Async all the way' principle forbids the use of `.Result`, `.Wait()`, and `Task.Run()`.
  - The evidence explicitly says no .Result, .Wait(), or Task.Run() under Async all the way, matching the claim's prohibition.
- **PASS** In Continuum Engine, every public method accepts and propagates a CancellationToken.
  - The evidence explicitly states every public method accepts and propagates CancellationToken, exactly as claimed.
- **PASS** In Continuum Engine, business logic must never be placed in endpoints.
  - The evidence states no business logic in endpoints, matching the claim's prohibition without adding an alternative.
- **PASS** In Continuum Engine, the architectural layering is Endpoints → services → repos/clients.
  - The evidence gives the layering Endpoints to services to repos or clients, matching the claim as a statement of architecture.
- **PASS** In Continuum Engine, the boundary between endpoints, services, and repos/clients is strict.
  - The evidence in the same layering bullet states a strict boundary, and the claim names the endpoints, services, and repos or clients from that bullet.
- **PASS** In Continuum Engine, multi-step logic in repo operations is unified into single SQL using CTEs or multi-table UPDATEs.
  - The evidence directs unifying multi-step logic into single SQL using CTEs or multi-table UPDATEs, matching the claim.
- **FAIL** In Continuum Engine, Postgres owns atomicity. — wrong kind (should be Design)
  - The evidence directs letting Postgres own atomicity without presenting alternatives, so the claim states a design responsibility rather than a choice between stated alternatives.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The evidence explicitly states CAS return values are never discarded, matching the claim.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence defines a false CAS return value as meaning the precondition failed, matching the claim as a definition.
- **PASS** In Continuum Engine, when a CAS return value is false, the developer must throw or log.
  - The evidence in the CAS bullet directs throw or log for the false case, matching the claim's required response.
- **PASS** In Continuum Engine, failure paths get equal design attention to success paths.
  - The evidence states failure paths get equal design attention, and the claim's comparison to success paths is the implied basis for equal attention.
- **PASS** In Continuum Engine, for every workflow phase, developers must consider what happens if the phase fails after the prior phase succeeded.
  - The evidence asks for every workflow phase what happens if it fails after the prior phase succeeded, matching the claim's required consideration.
- **PASS** In Continuum Engine, when a workflow phase fails, developers must determine whether the state is recoverable.
  - The evidence asks whether the state is recoverable in the failure-path bullet, matching the claim's required determination for a failed phase.
- **PASS** In Continuum Engine, tenant verification must be performed on every mutation.
  - The evidence explicitly states tenant verification on every mutation, matching the claim.
- **PASS** In Continuum Engine, tenant verification is required on every mutation because each HTTP call is an independent trust boundary.
  - The evidence gives both tenant verification on every mutation and the independent trust boundary reason, matching the claim as a rule with its reason.
- **PASS** In Continuum Engine, a call must never rely on a prior call's tenant validation.
  - The evidence states never rely on a prior call's validation, and the claim correctly qualifies that validation as tenant validation from the same bullet.
- **PASS** In Continuum Engine, Redis is the fast path.
  - The evidence states Redis is the fast path, matching the claim as a statement of architectural role.
- **PASS** In Continuum Engine, Postgres is truth.
  - The evidence states Postgres is truth, matching the claim as a statement of architectural role.
- **PASS** In Continuum Engine, the architecture must not be flipped to Postgres-first without being asked.
  - The evidence states do not flip to Postgres-first without being asked, matching the claim's prohibition and condition.
- **PASS** In Continuum Engine, cached projections must be invalidated after a CAS operation when rowsAffected > 0.
  - The evidence states invalidation on rowsAffected greater than zero after CAS, matching the claim's condition and requirement.
- **PASS** In Continuum Engine, cached projections are invalidated via SafeRemoveAsync.
  - The evidence states cached projections are invalidated via SafeRemoveAsync, matching the claim's mechanism without overstating the condition.
- **PASS** In Continuum Engine, cache invalidation is best-effort and must never block on cache failure.
  - The evidence parenthetically describes cache invalidation as best-effort and never blocking on cache failure, matching the claim as a single qualification.
- **PASS** In Continuum Engine, data should be streamed, not buffered.
  - The evidence states stream, don't buffer, matching the claim's direction without adding a new condition.
- **PASS** In Continuum Engine, the gateway must not perform full-output serialization.
  - The evidence states no full-output serialization in the gateway, matching the claim's prohibition.
- **FAIL** In Continuum Engine, the gateway streams data from Redis directly to the HTTP response. — wrong kind (should be Behaviour)
  - The evidence gives the Redis to HTTP response stream in the gateway bullet, and the claim states that action by the gateway rather than a structural part or dependency.
- **PASS** In Continuum Engine, buffers must be reused in hot loops.
  - The evidence directs reuse buffers in hot loops, matching the claim.
- **PASS** In Continuum Engine, one cancellation token is used; connect and iterate tokens must not be split.
  - The evidence states one cancellation token and do not split connect versus iterate tokens, matching the claim as a single token rule.
- **PASS** In Continuum Engine, the [EnumeratorCancellation] attribute makes WithCancellation() additive.
  - The evidence states the EnumeratorCancellation attribute makes WithCancellation additive, matching the claim about how the mechanism works.
- **PASS** In Continuum Engine, existence checks on hot paths are folded into mutation SQL; no separate SELECT is used.
  - The evidence directs folding existence checks into mutation SQL with no separate SELECT, matching the claim as a single hotpath rule.
- **PASS** In Continuum Engine, JSONB deserialization and full-row loads must not occur on streaming paths.
  - The evidence states no JSONB deserialization or full-row loads on streaming paths, matching the claim's prohibition.
- **PASS** In Continuum Engine, redundant failure handling must be avoided; before adding error handling at a higher layer, developers must verify the lower layer doesn't already handle it.
  - The evidence states no redundant failure handling and directs verifying the lower layer before adding higher-layer handling, matching the claim as one rule and procedure.
- **PASS** In Continuum Engine, after removing an enum variant, developers must search for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence lists searching for string literals, comments, mirrored variants in other enums, and documentation after removing an enum variant, matching the claim's list.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **FAIL** Continuum Engine needs Docker Desktop and LM Studio running. — wrong kind (should be Design)
  - Evidence states Continuum needs Docker Desktop and LM Studio running and the claim asserts that same dependency for Continuum Engine without adding a condition.
- **PASS** In Continuum Engine, Docker Desktop and LM Studio must never be shut down as part of a task.
  - Evidence says never shut either down as part of a task and the claim restates that prohibition for Docker Desktop and LM Studio in Continuum Engine.
- **PASS** The one exception to not shutting down LM Studio in Continuum Engine is the VRAM-leak restart described in `docs/models/LOCAL_LLM.md`.
  - Evidence identifies LM Studio's one exception as the VRAM-leak restart in the cited file and the claim states that exception accurately.
- **PASS** In Continuum Engine, Docker must be started only with the command `docker desktop start`.
  - Evidence says start Docker only with docker desktop start and the claim states that exclusive command requirement for Continuum Engine.
- **PASS** The command `docker desktop start` is idempotent.
  - In context the evidence's it refers to docker desktop start and the claim names that command as idempotent.
- **PASS** In Continuum Engine, Docker must never be force-killed.
  - Evidence explicitly says never force-kill Docker and the claim extracts only that prohibition.
- **PASS** In Continuum Engine, Docker's Reset to factory defaults must never be used, because it deletes the persistent volumes.
  - Evidence prohibits Reset to factory defaults and gives the reason that it deletes the persistent volumes and the claim preserves both rule and reason.
- **PASS** Docker's Reset to factory defaults deletes the persistent volumes.
  - Evidence states Reset to factory defaults deletes the persistent volumes and the claim states that behaviour directly.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, such as a background task or a tool call.
  - Evidence prohibits launching Docker from a process that may be killed such as a background task or tool call and the claim restates that prohibition.
- **PASS** When Docker is killed along with its parent process, Docker exits uncleanly and the socket files it leaves behind crash its next start.
  - Evidence states Docker killed with its parent exits uncleanly and its socket files crash its next start and the claim presents both consequences for that situation.
- **PASS** In Continuum Engine, the AppHost's pre-launch starts Docker detached.
  - In context the evidence's it refers to Docker and the claim states the AppHost's pre-launch starts Docker detached, omitting only the reason.
- **PASS** The AppHost's pre-launch starts Docker detached because Docker killed along with its parent exits uncleanly and the socket files it leaves crash its next start.
  - The evidence's this reason refers to the preceding sentence about unclean exit and socket files crashing the next start and the claim expands that reason accurately for the detached pre-launch.
- **PASS** In Continuum Engine, a destructive command's path must never be built from a value that could be empty.
  - Evidence prohibits building a destructive command's path from a value that could be empty and the claim states that prohibition directly.
- **PASS** In Continuum Engine, before building a destructive command's path, the value must be asserted to be absolute and non-empty, and the path must be printed first.
  - Evidence requires asserting absolute and non-empty and printing it first and the claim preserves both checks and that first ordering before building the path.
- **FAIL** In Continuum Engine, a shell's working directory is often the repository root. — wrong kind (should be Behaviour)
  - Evidence states a shell's working directory is often the repository root and the claim preserves that often qualifier without adding a today status claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **FAIL** In Continuum Engine, the target framework is .NET 10 with C# 14.0. — wrong kind (should be Design)
  - Evidence states .NET 10 and C# 14.0 and the claim restates that target without adding conditions.
- **PASS** In Continuum Engine, code must not target older frameworks than .NET 10 / C# 14.0.
  - Evidence says do not target older frameworks and the claim restates that prohibition for the stated versions.
- **PASS** In Continuum Engine, the only data access libraries used are Dapper and Npgsql.
  - Evidence says Dapper and Npgsql only and the claim states those as the only data access libraries without adding other restrictions.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - Evidence lists parameterized, co-located, and never concatenated and the claim restates all three as requirements.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script, not by adding a new script.
  - Evidence says schema and seed changes edit the original init script and the claim restates that as opposed to adding a new script.
- **PASS** In Continuum Engine, schema changes are made by editing the CREATE statement in Continuum.PostgreSql/Scripts/00_init/.
  - Evidence gives the CREATE in the 00_init path as the schema change location and the claim states that specifically.
- **PASS** In Continuum Engine, seed data changes are made by editing the row in Scripts/01_seed/.
  - Evidence gives the row in the 01_seed path as the seed change location and the claim states that specifically.
- **PASS** In Continuum Engine, update scripts must never be added.
  - Evidence says never add an update script and the claim restates that prohibition.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script.
  - Evidence says DbUp journals by name so an existing database does not re-run an edited script and the claim restates that mechanism.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script, as described in Continuum.AppHost/README.md.
  - Evidence says rebuild the dev database to apply an edited script and points to the README and the claim restates both.
- **FAIL** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests. — wrong kind (should be Behaviour)
  - Evidence says the dev database data is disposable and dropped after extraction tests and the claim restates both parts of that lifecycle.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - Evidence says the init scripts alone must always build the current database and the claim restates that requirement.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - Evidence says existing update scripts get folded into the init scripts and deleted and the claim restates that action.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - Evidence says Temporal workflows are deterministic and the claim restates that requirement.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Activities, not in Temporal workflows themselves.
  - Evidence says non-determinism only inside Activities and the claim restates that restriction as excluding Temporal workflows.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - Evidence says clients never see Redis keys and only Gateway URLs plus attach tokens and the claim restates both sides.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - Evidence says Gateways never call inference providers and the claim restates that prohibition.
- **PASS** In Continuum Engine, only Workers execute inference.
  - Evidence says only Workers execute inference and the claim restates that exclusivity.
- **PASS** In Continuum Engine, Span-based overloads of CommunityToolkit are preferred.
  - Evidence says prefer Span-based overloads for CommunityToolkit and the claim preserves that preference.
- **FAIL** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays. — unfaithful
  - Evidence states zero-copy with no intermediate byte arrays in a preference context but the claim upgrades it to a must for all CommunityToolkit usage.
- **PASS** In Continuum Engine, code must be benchmarked before assuming performance characteristics.
  - Evidence says benchmark before assuming and the claim restates that as benchmarking before assuming performance characteristics.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - Evidence gives the hot-path and allocation-sensitive trigger and BenchmarkDotNet requirement and the claim restates that trigger without adding omitted details.
- **FAIL** In Continuum Engine, BenchmarkDotNet benchmarks are written in src/Core/Utilities/Continuum.Benchmarks, and older suites in src/Benchmarks/ move there as they are touched. — not atomic
  - Evidence gives both the benchmark location and the migration of older suites but the claim bundles those two distinct placement rules into one statement.
- **PASS** In Continuum Engine benchmarks, [MemoryDiagnoser] and [ShortRunJob] are used to measure allocations empirically.
  - Evidence says use MemoryDiagnoser and ShortRunJob to measure allocations empirically and the claim restates that practice.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - Evidence says commit the benchmark alongside the code so the decision is reproducible and the claim restates the rule and reason.
- **PASS** In Continuum Engine, numbers are evidence for performance decisions, not gut feel.
  - Evidence says gut feel is not evidence and numbers are and the claim restates that preference for performance decisions.
- **PASS** In Continuum Engine, a parameter must never be fitted on a metric that a weaker setting improves for free.
  - Evidence says never fit a parameter on a metric a weaker setting improves for free and the claim restates that prohibition.
- **FAIL** In Continuum Engine, fitting on recall alone drives the retrieval threshold until the gate stops firing, because recall rises monotonically as the threshold falls, improving the headline number while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - Evidence describes recall monotonicity driving the threshold until the gate stops firing and improving the headline while the mechanism dies and the claim restates that causal explanation.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - Evidence says fit on a balanced objective of recall and correct abstention and the claim restates that objective.
- **PASS** In Continuum Engine, where a mechanism has an invariant, it is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - Evidence says apply an invariant as an admissibility filter over the parameter grid rather than judging cells by eye and the claim restates that conditional rule.
- **PASS** On 2026-09-21, the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units; as a judgement call it would have been judged wrong.
  - Evidence reports rejection on the stated date for failing cold-start reachability by the stated margin and the judgement-call counterfactual and the claim restates both.
- **PASS** In Continuum Engine, the primary source must be read directly and not summarised.
  - Evidence says read the primary source and do not summarise it and the claim restates the direct-read requirement.
- **FAIL** In Continuum Engine, a search summary is not a citation. — wrong kind (should be Definition)
  - Evidence states a search summary is not a citation and the claim restates that classification.
- **FAIL** On 2026-09-21, four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after installing pdftotext -layout, the re-read overturned five claims, three about the codebase's own activation spec. — not atomic, wrong kind (should be Status)
  - Evidence reports both working from summaries without an extractor and a re-read overturning claims after installation but the claim bundles two distinct historical events into one statement.
- **FAIL** In Continuum Engine, pdftotext is available and should be used; if a paper is not already in docs/research/, curl -sk should be used to fetch it. — not atomic
  - Evidence gives pdftotext availability and use plus a conditional curl fetch but the claim bundles those distinct tool instructions into one statement.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary with an explanation, so the recheck list already exists when access arrives.
  - Evidence says mark the claim as secondary and say why so the recheck list already exists and the claim restates the rule and reason.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - Evidence says never quote an example model settings as an architecture default and the claim restates that prohibition.
- **PASS** ACT-R tutorial models set :rt to −2, :ans to 0.4, and :lf to 0.63, but the architecture defaults are 0.0, nil, and 1.0 respectively.
  - Evidence lists tutorial values and architecture defaults in the same order and the claim restates both with the respectively mapping.
- **FAIL** In Continuum Engine, multiple secondary sources repeat ACT-R tutorial numbers as canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - Evidence says secondary sources repeat tutorial numbers as canonical and the error propagates into fitted constants and the claim restates that propagation.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - Evidence says defaults come from the manual or the source and never from a worked example and the claim restates that source rule.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - Evidence says an evaluation corpus may not contain documents describing the evaluation and the claim restates that prohibition.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in docs/research/memory/ overstated recall by 8 points for an entire session. — not atomic, wrong kind (should be Behaviour)
  - Evidence gives the general gold-scoring inflation mechanism and a specific eight-point results-table incident but the claim bundles the general mechanism and separate historical example into one statement.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - Evidence says hand-maintained exclusion lists do not work because the contaminating document is always written after the list and the claim restates the claim and reason.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - Evidence says enforce in code by failing the run if a corpus section mentions an arm or probe identifier and the claim restates that enforcement rule.

**Missed**
- BenchmarkDotNet benchmarks must compare candidate approaches.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** The Relay uses two transports for ephemeral push notifications.
  - The evidence states two transports for ephemeral push notifications and the claim asserts exactly that the Relay uses two transports for them, so it is sound.
- **PASS** The Relay's Raw WebSocket transport uses ContinuumWebSocket<T> and is client-agnostic, supporting Go, Rust, and Python.
  - The evidence identifies Raw WebSocket as ContinuumWebSocket<T> and client-agnostic for Go, Rust, and Python, and the claim asserts the same identification and scope, so it is sound.
- **PASS** The Relay's SignalR transport uses RelayHub and is convenient for .NET and JS clients via hub groups.
  - The evidence identifies SignalR as RelayHub and convenient for .NET / JS via hub groups, and the claim asserts the same transport, convenience, and mechanism, so it is sound.
- **PASS** The Relay provides best-effort delivery for its notifications.
  - The evidence states Relay is best-effort in the push-notification context and the claim asserts the same as best-effort delivery for its notifications, so it is sound.
- **PASS** In the Relay, durability comes from Redis Streams for replay and Postgres for truth.
  - The evidence states durability comes from Redis Streams for replay and Postgres for truth and the claim asserts the same two sources and roles, so it is sound.
- **PASS** In the Relay, clients are responsible for handling reconnection.
  - The evidence states clients handle reconnection and the claim asserts the same client responsibility without adding a stronger condition, so it is sound.

**Missed**
- Both Relay transports broadcast the same RelayEvent.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **FAIL** In Continuum Engine, the single generic WebSocket wrapper lives in Continuum.Sockets. — not standalone
  - Evidence states a single generic wrapper in Continuum.Sockets, matching the location claim, but the claim never names ContinuumWebSocket<T> in full, so it is not fully standalone.
- **PASS** In Continuum Engine, ILogger<ContinuumWebSocket<T>> is always the first constructor parameter of ContinuumWebSocket<T>.
  - Evidence states ILogger<ContinuumWebSocket<T>> is always the first constructor parameter, exactly as the claim asserts.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> uses WebSocketStream for all I/O.
  - Evidence states to use WebSocketStream for all I/O, matching the claim's rule about ContinuumWebSocket<T>.
- **PASS** In Continuum Engine, ContinuumWebSocket<T> never uses manual ArrayPool buffering.
  - Evidence states no manual ArrayPool buffering, equivalent to the claim's never-use assertion.
- **PASS** In Continuum Engine, the state properties of ContinuumWebSocket<T> (IsOpen, IsFaulted, NeedsReconnecting) are derived, not mutated.
  - Evidence states state properties are derived, not mutated, listing IsOpen, IsFaulted and NeedsReconnecting, exactly as claimed.
- **FAIL** In Continuum Engine, the state properties of ContinuumWebSocket<T> are IsOpen, IsFaulted, and NeedsReconnecting. — wrong kind (should be Design)
  - Evidence lists IsOpen, IsFaulted and NeedsReconnecting after 'State properties', supporting the enumeration, but listing the subject's parts is design rather than defining a term.
- **PASS** In Continuum Engine, the Closed property of ContinuumWebSocket<T> is defined as Task.WhenAny(_readTask, _writeTask).
  - Evidence defines Closed as Task.WhenAny(_readTask, _writeTask), exactly matching the claim's design description.
- **FAIL** In Continuum Engine, ReconnectAsync(WebSocket) in ContinuumWebSocket<T> swaps the socket and restarts loops, preserving channel references. — not atomic
  - Evidence states ReconnectAsync swaps the socket and restarts loops while preserving channel references, but the claim bundles three distinct behaviours into one assertion.
- **PASS** In Continuum Engine, ReconnectAsync(WebSocket) preserves channel references when swapping the socket and restarting loops.
  - Evidence states ReconnectAsync preserves channel references, and the claim asserts only that preservation in context, so it is sound and atomic.
- **PASS** In Continuum Engine, a client-side ContinuumWebSocket<T> requires an explicit connect; there is no auto-connect.
  - Evidence states client-side explicit connect with no auto-connect, matching the claim's rule.
- **PASS** In Continuum Engine, RelayDisconnectedException signals failure on the client side of ContinuumWebSocket<T>.
  - Evidence states RelayDisconnectedException signals failure client-side, exactly as the claim asserts.
- **PASS** In Continuum Engine, the server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct).
  - Evidence states server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct), exactly as the claim asserts.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine, the debugging rule 'Decompose first, guess never' means that when something isn't working end-to-end, developers should not keep restarting the full system hoping for different output.
  - The evidence states the 'Decompose first, guess never' rule and the prohibition on repeatedly restarting the full system for different output, and the claim restates that prohibition under the stated end-to-end failure condition.
- **PASS** In Continuum Engine, when something isn't working end-to-end, a developer should write the smallest possible integration test that isolates the suspect layer.
  - The evidence instructs writing the smallest possible integration test that isolates the suspect layer, and the claim states the same instruction in the end-to-end failure context from the same bullet.
- **PASS** In Continuum Engine debugging, a test that finds a bug in 2 seconds is always better than the 47th AppHost restart.
  - The evidence compares a test that finds the bug in 2 seconds favourably with the 47th AppHost restart, and the claim restates that comparison without changing its numbers or strength.
- **PASS** Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure.
  - The evidence states that Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure, and the claim repeats that structural fact exactly.
- **PASS** In Continuum Engine debugging, the integration test harness exists to be used for writing focused tests against failing layers.
  - The evidence says the integration test harness exists and should be used, and the same bullet's next sentence specifies focused tests against failing layers, which the claim combines into one use rule.
- **PASS** In Continuum Engine, when debugging a specific failing layer, a developer should write a focused test against the specific layer that's failing.
  - The evidence instructs writing a focused test against the specific layer that is failing, and the claim restates that instruction with the same failing-layer qualifier.
- **PASS** In Continuum Engine, the 'Strip the stack' debugging rule means that if the workflow isn't processing, developers should not debug through Console → API → Temporal → Worker.
  - The evidence gives the 'Strip the stack' rule and the prohibition on debugging through Console, API, Temporal and Worker when the workflow is not processing, and the claim restates both parts.
- **PASS** In Continuum Engine, if the workflow isn't processing, a developer should connect a TemporalClient directly, start a workflow, signal it, and query it.
  - The evidence lists connecting a TemporalClient directly and starting, signalling and querying a workflow, and the claim states that same direct procedure under the workflow-not-processing condition from the same bullet.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly works, the problem is upstream.
  - The evidence states that if that direct TemporalClient procedure works, the problem is upstream, and the claim states the same inference for the direct approach.
- **PASS** In Continuum Engine debugging, if connecting a TemporalClient directly doesn't work, the problem is in the workflow.
  - The evidence states that if that direct TemporalClient procedure does not work, the problem is in the workflow, and the claim states the same inference for the direct approach.
- **PASS** In Continuum Engine, the 'Strip the stack' debugging rule advocates a binary search approach, not full-stack prayer.
  - The evidence contrasts binary search with full-stack prayer, and the claim attributes that same contrast to the 'Strip the stack' rule without changing the chosen approach.

**Missed**
- After writing a focused test, run it.
- Read the assertion failure after running the focused test.
- Fix the code after reading the assertion failure.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine's Code Style, code follows existing patterns.
  - The evidence says to follow existing patterns and the claim restates that coding rule without adding a condition or scope.
- **PASS** In Continuum Engine's Code Style, comments are written only when they explain non-obvious behavior.
  - The evidence says no comments unless they explain non-obvious behavior and the claim restates that restriction exactly.
- **PASS** In Continuum Engine's Code Style, primary constructors are used where the codebase already does.
  - The evidence says to use primary constructors where the codebase does and the claim restates that conditional use.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is used in `Core/` only.
  - The evidence restricts `ConfigureAwait(false)` to `Core/` only and the claim restates that restriction.
- **PASS** In Continuum Engine's Code Style, comments are simple, succinct, and written only when needed.
  - The evidence heading requires comments to be simple, succinct, and only when needed and the claim restates all three qualities.
- **PASS** In Continuum Engine's Code Style, a comment is one line unless one line genuinely will not do.
  - The evidence says a comment is one line unless one line genuinely will not do and the claim restates that length limit.
- **PASS** In Continuum Engine's Code Style, a `<summary>` is usually enough for a comment.
  - The evidence says a `<summary>` is usually enough and the claim restates that with the qualifier usually preserved.
- **PASS** In Continuum Engine's Code Style, `<remarks>` is used only for a trap that will cost someone an afternoon.
  - The evidence says to reach for `<remarks>` only for a trap that will cost someone an afternoon and the claim restates that sole use.
- **PASS** In Continuum Engine's Code Style, comments never include history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence bans history in code and lists those examples and the claim restates the ban with the same examples.
- **FAIL** In Continuum Engine, tracking history is git's job and the journal's job, not the code's. — wrong kind (should be Rule)
  - The evidence in the no-history bullet assigns history tracking to git and the journal rather than code, so the claim restates a rule and its reason rather than a choice between alternatives.
- **PASS** In Continuum Engine's Code Style, comments never include rationale essays such as restating the design doc, re-arguing a decision, or explaining what a rename touched.
  - The evidence bans rationale essays and lists restating the design doc, re-arguing a decision, and explaining rename effects and the claim restates that ban.
- **PASS** In Continuum Engine's Code Style, if the reader needs the design doc, the comment links the doc.
  - The evidence says to link the doc if the reader needs it and the claim restates that conditional link for the design doc in context.
- **PASS** In Continuum Engine's Code Style, comments describe the trap, not the code; if the line reads plainly, the comment says nothing.
  - The evidence says to comment the trap not the code and to say nothing when a line reads plainly and the claim restates both facets of that rule.
- **PASS** In Continuum Engine's Code Style, a comment like `// Redis is the fast path` above a Redis call is considered noise.
  - The evidence calls the Redis fast-path comment noise and the claim restates that example as noise.
- **PASS** In Continuum Engine's Code Style, eight lines of doc comment on a `const string` is always wrong; comment length must earn itself.
  - The evidence requires length to earn itself and says eight lines on a `const string` is always wrong and the claim restates both parts of that rule.
- **PASS** In Continuum Engine's Code Style, if a comment is longer than the thing it describes, the comment is cut or moved to a doc.
  - The evidence says to cut or move a comment longer than the thing it describes to a doc and the claim restates that remedy.
- **PASS** In Continuum Engine's Code Style, braces are always used and never omitted.
  - The evidence says always use braces and never omit them and the claim restates that formatting rule.
- **PASS** In Continuum Engine's Code Style, a single-line if statement is formatted as `if (condition) { statement; }`.
  - The evidence gives the single-line form `if (condition) { statement; }` and the claim restates that example form.
- **PASS** In Continuum Engine's Code Style, braces in multi-line statements are placed on separate lines.
  - The evidence says multi-line braces go on separate lines and the claim restates that placement rule.
- **PASS** In Continuum Engine's Code Style, `ILogger<T>` is always the first constructor/method parameter.
  - The evidence says `ILogger<T>` is always the first constructor or method parameter and the claim restates that position rule.
- **PASS** In Continuum Engine's Code Style, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The evidence places `private static readonly string` fields directly above the first method using them and the claim restates that SQL placement.
- **PASS** In Continuum Engine's Code Style, INSERT/UPDATE statements use one column per line for clean diffs.
  - The evidence requires one column per line in INSERT or UPDATE for clean diffs and the claim restates the format and its reason.
- **PASS** In Continuum Engine's Code Style, explicit anonymous types are used for Dapper binding, and records/DTOs are never passed directly.
  - The evidence requires explicit anonymous types for Dapper binding and forbids passing records or DTOs directly and the claim restates both sides of that rule.
- **PASS** In Continuum Engine's Code Style, JSONB constructor parameters are named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence names JSONB constructor parameters `{Property}Json` of type `string?` for Dapper mapping and the claim restates that naming and type.
- **PASS** In Continuum Engine's Code Style, computed typed JSONB properties deserialize once at construction.
  - The evidence says computed typed properties deserialize once at construction and the claim restates that JSONB design behavior.
- **PASS** In Continuum Engine's Code Style, JSONB columns are aliased in SQL with the pattern `metadata AS MetadataJson`.
  - The evidence gives the SQL alias example `metadata AS MetadataJson` and the claim restates that alias pattern.
- **PASS** In Continuum Engine's Code Style, JSONB writes bind back to the column name.
  - The evidence says writes bind back to the column name and the claim restates that JSONB write rule.
- **PASS** In Continuum Engine's Code Style, the repository never touches `System.Text.Json`.
  - The evidence says the repo never touches `System.Text.Json` and the claim restates that prohibition for the repository.
- **PASS** In Continuum Engine's Code Style, cache code is extracted into reusable `static` helpers with `<T>`.
  - The evidence says to extract cache code into reusable `static` helpers with `<T>` and the claim restates that extraction rule.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a read failure returns null.
  - The evidence lists null on read failure under best-effort cache handling and the claim restates that read-failure behavior.
- **PASS** In Continuum Engine's Code Style, cache handling is best-effort: a write failure is swallowed.
  - The evidence lists swallowing write failure under best-effort cache handling and the claim restates that write-failure behavior.
- **PASS** In Continuum Engine's Code Style, cache handling logs warnings on failures.
  - The evidence lists logging warnings under best-effort cache handling and the claim restates that warning behavior on failures.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) for its testing.
  - The evidence states xUnit v3 with ValueTask-based IAsyncLifetime and the claim asserts exactly that testing stack, so it is sound.
- **PASS** In Continuum Engine, collection-scoped fixtures are shared via ICollectionFixture<T>.
  - The evidence states collection-scoped fixtures are provided via ICollectionFixture<T> and the claim asserts that sharing mechanism, so it is sound.
- **PASS** In Continuum Engine, t.Run() compound tests are forbidden.
  - The evidence states there are no t.Run() compound tests and the claim asserts that such tests are forbidden, so it is sound.
- **PASS** In Continuum Engine, unit tests live with their project.
  - The evidence states unit tests live with their project and the claim asserts the same placement, so it is sound.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder.
  - The evidence states a Continuum.Foo project gets a sibling Continuum.Foo.Tests in the same folder and the claim asserts the same naming and location, so it is sound.
- **PASS** In Continuum Engine, a unit test project's reference graph must be kept as narrow as the project it covers.
  - The evidence instructs keeping the test assembly reference graph as narrow as the covered project and the claim asserts that requirement, so it is sound.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - The evidence gives a criterion for ceasing to be a unit test when a project pulls in half the solution and the claim asserts that definitional boundary rather than a must-not rule, so the kind should be Definition.
- **PASS** Continuum Engine keeps unit test reference graphs narrow because consolidating unit tests caused assembly overreach, where one test project transitively referenced everything and a change anywhere rebuilt and re-ran the lot.
  - The evidence presents narrowness as deliberate because consolidation caused assembly overreach, rebuilds and reruns, and the claim asserts that decision with its reason, so it is sound.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, located at src/Aspire/.
  - The evidence places integration tests in Continuum.Integration.Tests at src/Aspire/ and the claim asserts that location, so it is sound.
- **PASS** Continuum.Integration.Tests has one project, one PlatformFixture, and one Aspire platform boot, so containers start once rather than once per assembly.
  - The evidence states one project, one PlatformFixture and one Aspire boot so containers start once and the claim asserts that consolidated design and its consequence, so it is sound.
- **PASS** Continuum.Integration.Tests uses one PlatformFixture and one Aspire platform boot so that containers start once rather than once per assembly.
  - The evidence links the single PlatformFixture and single boot to containers starting once rather than per assembly and the claim asserts that purpose, so it is sound.
- **PASS** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")].
  - The evidence instructs sharing the fixture via [Collection("Platform")] and the claim identifies the PlatformFixture as the subject shared that way, so it is sound.
- **FAIL** Continuum.Integration.Tests requires Docker. — wrong kind (should be Design)
  - The evidence states integration tests require Docker and the claim asserts that dependency, so the kind should be Design because it states what the subject depends on.
- **PASS** Continuum.Integration.Tests has a folder structure of Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, and Services/.
  - The evidence lists Infrastructure/ with fixtures, credentials and null doubles plus Repos/, Clients/ and Services/ and the claim asserts that folder structure, so it is sound.
- **PASS** In Continuum.Integration.Tests, the Infrastructure/ folder contains fixtures, credentials, and null doubles.
  - The evidence lists fixtures, credentials and null doubles under Infrastructure/ and the claim asserts that contents for Continuum.Integration.Tests, so it is sound.
- **PASS** In Continuum Engine, the dividing line between unit tests and integration tests is Docker, not layer.
  - The evidence states the dividing line is Docker rather than layer and the claim asserts that choice between alternatives, so it is sound.
- **PASS** In Continuum Engine, a test that needs a live container is an integration test and belongs in the consolidated project (Continuum.Integration.Tests).
  - The evidence states a test needing a live container is an integration test for the consolidated project and the section identifies that project as Continuum.Integration.Tests, so the claim is sound.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - The evidence states a test running on NSubstitute mocks alone belongs next to its project and the claim asserts that placement, so it is sound.
- **PASS** Continuum.Models.Tests is the exception: it holds every model test, unit and integration, because all model code is one project.
  - The evidence presents Continuum.Models.Tests as an exception holding every model test because model code is one project and the claim asserts that decision with its reason, so it is sound.
- **PASS** Continuum.Models.Tests store tests need only Postgres, so they run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection.
  - The evidence states store tests need only Postgres and run on the shared PostgresFixture in the ModelStore collection and the claim asserts that design, so it is sound.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence states host- or Temporal-driving tests, such as extraction or agent end-to-end tests, still belong in Continuum.Integration.Tests and the claim asserts that placement, so it is sound.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - The evidence states a model-needing test loads nothing itself and cites LOCAL_LLM U13 and the claim asserts the same rule with the same qualifier, so it is sound.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded and calls Assert.Skip naming the profile to load when the model isn't loaded.
  - The evidence states such a test checks that the model is loaded and calls Assert.Skip naming the profile when it is not and the claim asserts that behaviour, so it is sound.
- **FAIL** In Continuum Engine, a model-needing test must skip when the model isn't loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Rule)
  - The evidence states the test must call Assert.Skip because LM Studio would otherwise silently use a loaded model and the claim asserts that must-do rule with its reason, so the kind should be Rule.

