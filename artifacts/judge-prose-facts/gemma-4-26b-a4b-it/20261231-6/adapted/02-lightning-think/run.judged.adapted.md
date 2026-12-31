# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **FAIL** One governing spirit and four mechanical invariants govern the Context Store. — wrong kind (should be Design)
  - The evidence lists the components, and the claim identifies them as the governing elements of the Context Store as indicated by the title.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence explicitly states the precedence order of the laws.
- **PASS** Each law of the Context Store is subordinate to the one above it and meaningless without it.
  - The evidence describes the dependency relationship between the laws.
- **PASS** Law Zero governs where the four mechanical invariants are silent.
  - The evidence states Law Zero's function regarding the silence of the other laws.

**Missed**
- The laws of the Context Store are proposed.
- The laws constrain the schema, repository, service, retrieval, and agent tooling.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **FAIL** Asimov's laws require a robot to act to prevent harm. — wrong kind (should be Behaviour)
  - The evidence explicitly states that Asimov's laws are action-directing and require a robot to act to prevent harm.
- **PASS** A memory store must not become a system that decides what is good for you and does it.
  - The evidence explicitly states that a memory store must not become a system that decides what is good and does it.
- **FAIL** The Hippocratic model fits better than Asimov's laws for a memory store. — wrong kind (should be Decision)
  - The evidence directly compares the models and states the Hippocratic model fits better.
- **FAIL** *Primum non nocere* is a restraint for these four laws. — unfaithful, not standalone, wrong kind (should be Definition)
  - The evidence states that both Primum non nocere and the four laws are restraints, but it does not state that one is a restraint for the others.
- **FAIL** None of the four laws tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Behaviour)
  - The evidence states that none of the laws tells the store to perform those specific actions.
- **FAIL** Every one of the four laws is a prohibition. — wrong kind (should be Definition)
  - The evidence states that every one of the laws is a prohibition.
- **FAIL** The four laws are: lose nothing silently, lose nothing irreversibly, and where you must lose, say so. — wrong kind (should be Definition)
  - The evidence provides the text of the obligation that the four laws represent.
- **PASS** Do not destroy information in the context store.
  - The evidence says 'Do not destroy it', which refers to information in the context store.
- **PASS** Do not make information unreachable in the context store.
  - The evidence says 'Do not make it unreachable', which refers to information in the context store.
- **PASS** Do not let information go unchallengeable in the context store.
  - The evidence says 'Do not let it go unchallengeable', which refers to information in the context store.
- **PASS** Do not obscure where information came from in the context store.
  - The evidence says 'Do not obscure where it came from', which refers to information in the context store.
- **PASS** The four laws are a single obligation applied to the four ways information gets lost: deletion, burial, silencing, and laundering.
  - The evidence describes the nature and application of the four laws.
- **FAIL** A store that only ever refrains can be corrected. — wrong kind (should be Behaviour)
  - The evidence describes a property of a store that only refrains.
- **FAIL** A store that acts on its own judgement of what is true has to be right. — wrong kind (should be Behaviour)
  - The evidence describes a property of a store that acts on its own judgement.
- **FAIL** An earlier draft of the laws said simply "first, lose nothing." — wrong kind (should be Status)
  - The evidence mentions an earlier draft with a specific phrase.
- **FAIL** Unachievable principles are precisely the ones that get quietly abandoned, which is the failure mode described under *The honest problem with spirit clauses*. — wrong kind (should be Behaviour)
  - The evidence explains the failure mode of unachievable principles.
- **FAIL** This system loses information constantly and by necessity: a context budget forces omission, retention windows prune events, and erasure requests destroy rows. — not standalone
  - The evidence describes why and how the system loses information.
- **FAIL** A principle that those all violate is a principle nobody can act on. — not standalone, wrong kind (should be Design)
  - The evidence states a general principle about principles that are violated by the laws.
- **FAIL** Two clarifications on the medical analogy are provided because both cut against the simple reading. — wrong kind (should be Purpose)
  - The evidence states that two clarifications are provided and why.
- **FAIL** *Primum non nocere* is not a prohibition on harm. — wrong kind (should be Definition)
  - The evidence states that Primum non nocere is not a prohibition on harm.
- **PASS** Surgeons cut people open.
  - The evidence contains the factual statement about surgeons.
- **PASS** *Primum non nocere* is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence defines Primum non nocere as a priority ordering and provides an analogy.
- **PASS** The four laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence describes how the four laws should be interpreted.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - The evidence describes the specific limitation of 'do no harm'.
- **FAIL** This system has trolley cases. — not standalone
  - The evidence states the system has trolley cases.
- **FAIL** Precedence information can be found at [Precedence](#precedence). — wrong kind (should be Design)
  - The evidence provides a reference to precedence information.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The principles "Be truthful" and "Do no evil" are unusable as written because their force depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — wrong kind (should be Status)
  - The evidence explains why these principles are unusable, which the claim asserts.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making "we comply with Law Zero" unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence describes the function and consequence of a spirit clause, which the claim asserts.
- **FAIL** Don't be evil failed for years before it was removed, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The evidence states a historical fact regarding the failure of 'Don't be evil', which the claim asserts.
- **FAIL** A definition that closes on itself, such as *good is what we do, and we do good*, is not merely weak but actively provides cover. — wrong kind (should be Behaviour)
  - The evidence explains the consequence of a self-closing definition, which the claim asserts.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Purpose)
  - The evidence states what Law Zero is not, which the claim asserts.
- **FAIL** Law Zero is a correspondence property: does what the system shows match what the system holds? — wrong kind (should be Definition)
  - The evidence defines Law Zero as a correspondence property, which the claim asserts.
- **FAIL** When both sides are inspectable, a mismatch between what the store holds and what the interface presents is a misrepresentation regardless of the claim's truth or agreed meaning of "truth", and nobody needs to adjudicate the world to detect the mismatch. — wrong kind (should be Behaviour)
  - The evidence states that inspectability allows mismatch detection without world adjudication, which the claim asserts.
- **FAIL** If the store holds a claim with one corroborating author and thin activation, and the interface presents it as settled, that is a misrepresentation whether or not the claim is true or anyone agrees about what "truth" means. — wrong kind (should be Behaviour)
  - The evidence provides a specific example of misrepresentation, which the claim asserts.
- **FAIL** The narrowing says nothing about whether the store's contents are good. — wrong kind (should be Status)
  - The evidence states the scope of the narrowing, which the claim asserts.
- **FAIL** The narrowing says only that the store may not lie about itself. — wrong kind (should be Purpose)
  - The evidence states the limitation imposed by the narrowing, which the claim asserts.
- **PASS** The store must not present a thin retrieval as a confident one.
  - The evidence is a direct instruction to avoid a specific type of presentation, which the claim asserts.
- **PASS** The store must not smooth away uncertainty because the interface looks better without it.
  - The evidence is a direct instruction to not smooth away uncertainty, which the claim asserts.
- **PASS** A system must say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand, because a system that cannot express ignorance will confabulate.
  - The evidence provides an instruction and its underlying reason, which the claim asserts.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence states the consequence of an inability to express ignorance, which the claim asserts.
- **PASS** A system must show the reasoning when asked, including when it is unflattering.
  - The evidence is a direct instruction to show reasoning, which the claim asserts.
- **PASS** A system must not imply more corroboration, more authority, or more currency than the record supports.
  - The evidence is a direct instruction to not imply excess, which the claim asserts.
- **FAIL** A store can be wrong about the world and still be truthful. — wrong kind (should be Status)
  - The evidence states that being wrong about the world does not preclude truthfulness, which the claim asserts.
- **PASS** A store cannot be truthful while misrepresenting what it holds.
  - The evidence states a requirement for truthfulness, which the claim asserts.

**Missed**
- Law Zero is harder to redefine because both sides of the correspondence property are inspectable.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The test for novel cases

- **FAIL** When the four laws are silent regarding a new feature, ranking tweak, agent tool, or UI affordance, the question about leaving the reader better informed is triggered. — unsupported, unfaithful, wrong kind (should be Rule)
  - The evidence provides the context for when a question is asked, but it does not state the content of the question, which the claim asserts.
- **FAIL** Does this leave the reader better informed, or merely better persuaded? — not standalone
  - The evidence provides the specific question, which the claim presents as a rule.
- **FAIL** If the honest answer is that the change merely persuades, it violates Law Zero, regardless of compliance with the other laws. — not standalone
  - The evidence states that choosing the second option results in a violation of Law Zero, which the claim accurately reflects.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** No claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The claim is a direct quote of the Second Law itself.
- **PASS** The First Law's cascade may remove a claim entirely at a user's request.
  - The claim identifies the specific exception allowed by the Second Law.
- **PASS** Preservation without reachability is a sealed vault.
  - The claim is a direct quote of the metaphor used in the text.
- **FAIL** A claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The claim is a direct quote defining the status of unretrievable claims.
- **PASS** In the Context Store's Second Law, the β floor inside the base-level log enforces activation asymptotes that never run to −∞.
  - The claim correctly combines the mechanism and its effect from the first enforcement row.
- **PASS** The β floor is applied inside the base-level log.
  - The claim states where the $\beta$ floor is located based on the table.
- **PASS** The ceiling is `min(raw, ceiling)`, which caps how high a claim goes and never pushes it below `τ`.
  - The claim is a direct quote of the second enforcement row.
- **FAIL** The ceiling never pushes a claim below `τ`. — wrong kind (should be Behaviour)
  - The claim describes the behavior of the ceiling as stated in the table.
- **PASS** Candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The claim is a direct quote of the third enforcement row.
- **FAIL** Union-based candidate generation ensures a dormant claim still reaches scoring. — wrong kind (should be Behaviour)
  - The claim describes the behavior/result of the candidate generation mechanism.
- **PASS** An unthresholded deliberate-search path exists alongside gated recall.
  - The claim is a direct quote of the fourth enforcement row.
- **PASS** `SearchCorpusAsync` implements the unthresholded deliberate-search path.
  - The claim correctly identifies the component responsible for the deliberate-search path.

**Missed**
- The $\beta$ floor is enforced by $B_i$.
- The ceiling is enforced by $ceiling(i)$.
- Unthresholded and union-based candidate generation is enforced by [RECALL_AND_ACTIVATION §3].

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states the laws are primarily remembered through stories of their failure.
- **PASS** The laws cannot make the store correct.
  - The evidence explicitly states the laws cannot make the store correct.
- **FAIL** The laws preserve that wrongness faithfully and explain it beautifully. — not standalone
  - The claim uses the pronoun 'that wrongness' without including the conditional context from the evidence, making it not standalone.
- **PASS** The laws do not prevent burial.
  - The evidence states the laws do not prevent burial.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence explains what reachability guarantees.
- **PASS** Ten thousand false claims can bury one true one without breaking a single law.
  - The evidence provides this specific scenario as a possibility.
- **FAIL** Independence-weighted corroboration (R3) blunts burial; it does not solve it. — wrong kind (should be Behaviour)
  - The evidence states R3 blunts but does not solve burial.
- **FAIL** The laws are enforced by code the operator controls. — wrong kind (should be Design)
  - The evidence states the laws are enforced by operator-controlled code.
- **PASS** The laws are only as strong as the audit trail the Fourth Law produces.
  - The evidence states the strength of the laws depends on the Fourth Law's audit trail.
- **FAIL** An operator who can change the code can change the audit. — wrong kind (should be Behaviour)
  - The evidence states that an operator's ability to change code allows them to change the audit.
- **FAIL** The laws are silent on truth, deliberately. — wrong kind (should be Status)
  - The evidence states the laws are deliberately silent on truth.
- **PASS** Someone can assert the Earth is flat and the store will keep it, surface it, and let it be contested.
  - The evidence uses the flat earth assertion as an example of how the laws behave.
- **FAIL** The laws will not let that claim become the only retrievable one. — not standalone
  - The claim uses the pronoun 'that claim' without including the specific antecedent from the evidence, making it not standalone.
- **PASS** The laws will not let the contrary evidence be deleted, hidden, or stripped of attribution.
  - The evidence states the laws protect contrary evidence from being deleted, hidden, or stripped of attribution.
- **FAIL** That is the whole of the protection, and it is weaker than one would like. It is also achievable, which the stronger version is not. — not atomic
  - The claim combines two distinct assertions: the nature of the protection and its achievability.
- **FAIL** The gap between the four of them is where the real risk lives. — wrong kind (should be Status)
  - The evidence states the risk lives in the gap between the four laws.
- **FAIL** Every failure above is a case the rules do not reach. — wrong kind (should be Status)
  - The evidence states the rules do not reach the failures mentioned.
- **FAIL** Burial is legal, misleading order is legal, unreadable provenance is legal. — not atomic
  - The claim contains three separate assertions about what is legal, which should be individual claims.
- **FAIL** That gap is exactly the territory Law Zero governs. — wrong kind (should be Purpose)
  - The evidence states Law Zero governs the gap.
- **FAIL** Law Zero is stated first and cannot be delegated to the code. — not atomic, wrong kind (should be Design)
  - The claim combines two distinct assertions about Law Zero: its ordering and its non-delegability.

**Missed**
- Failure modes of the laws should be written down rather than discovered.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **FAIL** In the ledger, money is stored as integer cents, never as a float. — unsupported
  - The evidence discusses money and a ledger, which is not the subject of the provided section.
- **FAIL** In the ledger, every write carries a key, so a retried write changes nothing. — unsupported
  - The evidence discusses idempotent writes in a ledger, which is not the subject of the provided section.
- **FAIL** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column. — unsupported, wrong kind (should be Rule)
  - The evidence discusses a CHECK constraint on a ledger, which is not the subject of the provided section.
- **PASS** In the Context Store, the Four Laws treat everything as if it were equally replaceable.
  - The evidence explicitly states that the Four Laws treat everything as if it were equally replaceable.
- **PASS** In the Context Store, Derived content includes entries and corpus chunked from an ingested document.
  - The evidence explicitly defines Derived content as entries and corpus chunked from an ingested document.
- **PASS** In the Context Store, Witnessed content includes a claim extracted from a conversation or a directly typed assertion.
  - The evidence explicitly defines Witnessed content as a claim extracted from a conversation or a directly typed assertion.
- **PASS** In the Context Store, Adjudicated content includes judgements such as this supersedes that, these two are the same, this source is unreliable, or this claim is wrong.
  - The evidence provides examples that define Adjudicated content.
- **PASS** Derived content is cheap.
  - The evidence directly states that Derived content is cheap.
- **FAIL** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store. — wrong kind (should be Behaviour)
  - The evidence describes the conditions under which Derived content is purged and rebuilt.
- **FAIL** Adjudications are the opposite of Derived content. — wrong kind (should be Status)
  - The evidence implies adjudications are the opposite of the previously mentioned Derived content.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and nothing regenerates them.
  - The evidence describes what adjudications are and that they cannot be regenerated.
- **PASS** In the Context Store, storing Adjudications in the same tables as regenerable content risks destroying the only irreplaceable thing in the system.
  - The evidence explains the risk of storing adjudications with regenerable content.
- **PASS** In the Context Store, Adjudications live in context_adjudications, which is append-only and outside the purge path.
  - The evidence specifies where adjudications live and their technical properties.

**Missed**
- The three tiers are distinguished by what survives a rebuild.
- Witnessed content is not reproducible because the moment happened once.
- Adjudicated content is never reproducible because it is human judgement.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The evidence directly states that a purge-and-rebuild creates new IDs, causing judgments to dangle.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence specifies the components that adjudications anchor on.
- **PASS** When the material has changed, the anchor fails to resolve, loudly.
  - The evidence describes the behavior of the anchor when material changes.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - The evidence provides a qualitative assessment that the loud failure is correct.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence explains the principle regarding judgment transfer and provides the reason.
- **PASS** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome.
  - The evidence describes the state of a dangling adjudication and its characterization.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence outlines the consequences of re-applying or dropping adjudications to justify the current approach.
- **FAIL** When the anchor fails to resolve, it does so loudly and that is correct rather than unfortunate. — not atomic, wrong kind (should be Rule)
  - The claim combines the behavior of the failure with the qualitative assessment of that failure.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence explains the principle regarding judgment transfer and provides the reason.
- **PASS** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome.
  - The evidence describes the state of a dangling adjudication and its characterization.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence outlines the consequences of re-applying or dropping adjudications to justify the current approach.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The evidence directly states that a purge-and-rebuild creates new IDs, causing judgments to dangle.
- **PASS** Adjudications anchor on content hash plus source path plus section path, which identity that a rebuild reproduces when the underlying material is unchanged.
  - The evidence specifies the anchor components and their stability during a rebuild.
- **FAIL** When the material has changed, the anchor fails to resolve loudly, which is correct rather than unfortunate. — not atomic, wrong kind (should be Rule)
  - The claim combines the behavior of the failure with the qualitative assessment of that failure.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - The evidence provides a qualitative assessment that the loud failure is correct.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence explains the principle regarding judgment transfer and provides the reason.
- **PASS** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome.
  - The evidence describes the state of a dangling adjudication and its characterization.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence outlines the consequences of re-applying or dropping adjudications to justify the current approach.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The evidence directly states that a purge-and-rebuild creates new IDs, causing judgments to dangle.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **FAIL** Being explicit about which parties are currently hard to tamper with answers the question of what is actually holding the system up, because the answer is changing. — unfaithful
  - The evidence states that being explicit is worth doing because the answer is changing, whereas the claim asserts that the act of being explicit itself is the answer to the question.
- **PASS** Today the reasoner is a partial check.
  - The claim is a direct and faithful transcription of the evidence.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The claim is a direct and faithful transcription of the evidence.
- **PASS** If the store is captured but the model is not, the model can notice decline to assert what the retrieval does not support or flag that a context looks one-sided.
  - The claim is a direct transcription of the evidence, despite missing a dash.
- **FAIL** That is a genuine if accidental separation of powers. — not standalone
  - The claim uses the pronoun 'That' to refer to a previous assertion, making it unclear without context.
- **FAIL** It is temporary that local models are not yet the default or fully viable in all contexts. — unfaithful
  - The claim misattributes the 'temporary' status to the viability of local models rather than the separation of powers, and it adds a generalization about all contexts.
- **PASS** Local models are already viable here with LM Studio as the default provider and will only get easier to run well.
  - The claim is a direct and faithful transcription of the evidence.
- **PASS** A locally-run model can be fine-tuned system-prompted or weight-edited to confabulate on command at which point the operator controls both the record and the reasoner and the separation is gone.
  - The claim is a direct transcription of the evidence, despite missing punctuation.
- **FAIL** Two consequences follow from the threat model discussion. — wrong kind (should be Purpose)
  - The claim is a structural transition about the document's organization rather than a factual assertion about the system.
- **PASS** No safeguard may depend on model behaviour because if enforcement leans on the LLM noticing it evaporates exactly when it is needed.
  - The claim is a direct and faithful transcription of the evidence.
- **PASS** The strongest argument is for keeping the Four Laws mechanical and in the data layer and for Law Zero being a correspondence property rather than a judgement the model is asked to make.
  - The claim is a direct and faithful transcription of the evidence.
- **PASS** The durable defence is tamper-evidence, not incorruptibility.
  - The claim is a direct and faithful transcription of the evidence.
- **PASS** Each context_lineage row carries a hash of its predecessor so that retroactive edits stop being silent the chain breaks and an operator can still change the audit but not invisibly.
  - The claim is a direct transcription of the evidence, combining the design and its reason.
- **PASS** AuthorKind.Agent should record which model and which version asserted a claim not merely an agent so that a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together.
  - The claim is a direct transcription of the evidence, combining the design and its reason.
- **FAIL** Both are cheap additions to context_lineage which is already append-only neither prevents capture but both make it legible afterwards the only category of defence that survives the operator being the adversary. — not standalone
  - The claim uses the pronoun 'Both' to refer to the mechanisms mentioned in previous claims, making it not standalone.

**Missed**
- The two proposed mechanisms (hash-chained lineage and model identity as provenance) have not yet been built.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** When two laws conflict, the lower number wins.
  - The evidence directly states the rule for resolving conflicts between laws.
- **FAIL** The lower number winning handles ordering. — wrong kind (should be Behaviour)
  - The evidence confirms that the mechanism of the lower number winning manages ordering.
- **PASS** The lower number winning does not handle the harder shape where every available option violates something and refusing to choose is itself a choice with consequences.
  - The evidence states the limitation of the lower-number rule.
- **FAIL** Restraint-only ethics have nothing to say about the trolley cases. — wrong kind (should be Status)
  - The evidence states that restraint-only ethics are inapplicable to the mentioned cases.
- **FAIL** "Do no harm" assumes a null action exists. — wrong kind (should be Design)
  - The evidence states the logical assumption behind the 'Do no harm' principle.
- **FAIL** The trolley problem is the standing counterexample, and this system has genuine trolley cases that are not hypotheticals but paths that execute on every request. — wrong kind (should be Status)
  - The evidence identifies the trolley problem as a counterexample and asserts the system's reality.
- **FAIL** In the Context Store's trolley case for Context budget, including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — wrong kind (should be Behaviour)
  - The evidence details the specific tension within the context budget case.
- **FAIL** In the Context Store's trolley case for Retention window, pruning old reference events destroys the record, and unbounded growth makes the store unusable which loses everything. — wrong kind (should be Behaviour)
  - The evidence describes the tension in the retention window case.
- **FAIL** In the Context Store's trolley case for Erasure request, honouring it destroys the record and refusing it harms the person; retaining by default is a decision, not neutrality. — wrong kind (should be Behaviour)
  - The evidence describes the tension in the erasure request case.
- **FAIL** In the Context Store's trolley case for Contested claim under budget, surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — wrong kind (should be Behaviour)
  - The evidence describes the tension in the contested claim case.
- **FAIL** In the Context Store's trolley case for Retrieval noise ε, accepting occasional retrieval failure entrenches the ranking's own bias per RECALL_AND_ACTIVATION §10. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The claim incorrectly attributes the entrenchment of bias to the 'lever' (accepting failure) rather than the 'null action' (determinism) described in the evidence.
- **FAIL** Assembly is structurally a trolley problem. — wrong kind (should be Design)
  - The evidence directly asserts the structural nature of assembly.
- **FAIL** Every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — wrong kind (should be Purpose)
  - The evidence explains the relationship between context, omission, and the Second Law.
- **FAIL** The laws are in tension with the operational reality of the system on every single request. — wrong kind (should be Status)
  - The evidence states the ongoing tension between laws and operational reality.
- **FAIL** Pretending otherwise would make the laws decorative. — wrong kind (should be Status)
  - The evidence states the consequence of ignoring the tension between laws and reality.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **FAIL** Three steps, in order, replace "do no harm" where harm is forced. — unsupported
  - The provided evidence only states that there are three steps in order, but does not mention that they replace 'do no harm'.
- **FAIL** This replaces "do no harm" where harm is forced. — not standalone
  - The claim uses the pronoun 'this' and does not name the subject in full.
- **PASS** **1. Prefer the reversible harm.**
  - The claim is a direct quote of the first rule.
- **PASS** In the resolution rule, omitting an entry from one context is reversible, because the next turn can include it.
  - The evidence directly supports the claim that omitting an entry is reversible because it can be included in the next turn.
- **PASS** In the resolution rule, deleting a row is not reversible.
  - The evidence states that deleting a row is not reversible.
- **PASS** In the resolution rule, pruning an event is not reversible.
  - The evidence states that pruning an event is not reversible.
- **PASS** In the resolution rule, where the choice is between a loss that can be undone and one that cannot, take the reversible one, even when it is larger in the moment.
  - The evidence directly supports the instruction to take the reversible loss even if it is larger.
- **FAIL** This principle is already load-bearing elsewhere in the design: decay is a view rather than a write, supersession appends rather than deletes. — not standalone
  - The claim uses the pronoun phrase 'This principle' to refer to the previous rule.
- **FAIL** Precedence just makes the reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Design)
  - The evidence describes how precedence functions as a tiebreaker for the reversible-harm principle.
- **PASS** **2. Make the choice visible. Never omit silently.**
  - The claim is a direct quote of the second rule.
- **PASS** In the resolution rule, the system cannot decide which side of a trolley case is better.
  - The evidence directly supports the claim that the system cannot decide between trolley case sides.
- **FAIL** In the resolution rule, the system can refuse to hide that it pulled the lever. — wrong kind (should be Behaviour)
  - The claim names the subject 'the system' and provides context.
- **PASS** In the resolution rule, an assembly that omits must say so — how many candidates cleared threshold, how many were included, on what ordering.
  - The evidence directly supports the requirement for an assembly that omits to provide specific details.
- **PASS** In the resolution rule, a pruning pass must record what it pruned.
  - The evidence directly supports the requirement for a pruning pass to record its actions.
- **FAIL** In the resolution rule, this is Law Zero as a correspondence property doing its actual work: if you lost something, representing the result as complete is a misrepresentation of what you hold. — not standalone, wrong kind (should be Definition)
  - The claim uses the pronoun 'this' to refer to the act of making a choice visible.
- **PASS** **3. Where the harm is irreversible and forced, escalate rather than decide.**
  - The claim is a direct quote of the third rule.
- **PASS** In the resolution rule, the system does not get to make an unrecoverable choice unilaterally.
  - The evidence directly supports the claim that the system cannot make unrecoverable choices unilaterally.
- **FAIL** In the resolution rule, it gets to demand one — from explicit configured policy, or from the neuromancer. — not standalone
  - The claim uses the pronoun 'it' to refer to the system.
- **PASS** In the resolution rule, an irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The evidence directly supports the claim that silent irreversible decisions are the worst outcome.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, one should build through the Console first, against the real stores and models.
  - The evidence explicitly instructs to build through the Console first, which the claim correctly captures as a rule.
- **PASS** In Continuum Engine, once a step works in the Console, one should move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence provides a conditional instruction to move steps into a Temporal workflow, which the claim accurately reflects.
- **FAIL** In Continuum Engine, the Console only parses arguments, composes DI and prints. — wrong kind (should be Behaviour)
  - The evidence describes the functional scope of the Console, and while the claim uses 'Rule', the text describes what the Console does (Behaviour).
- **FAIL** In Continuum Engine, the feature logic lives in a Core project, and the Console calls it through the service layer. — wrong kind (should be Design)
  - The claim describes the architectural structure of the system, which is Design, not a Rule.
- **FAIL** In Continuum Engine, the Console never resolves a repository. — wrong kind (should be Behaviour)
  - The evidence describes what the Console does not do, and while the claim uses 'Rule', this is a description of the Console's behaviour.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls.
  - The evidence describes how a Temporal activity is implemented, which the claim correctly identifies as Design.
- **PASS** In Continuum Engine, a Temporal workflow runs what the Console proved.
  - The evidence describes the functional outcome of the workflow, which the claim correctly identifies as Behaviour.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence provides an instruction for handling working prototypes, which the claim correctly identifies as a rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, .NET 10 / C# 14.0 must not target older frameworks.
  - The evidence explicitly states the versions and forbids targeting older frameworks.
- **PASS** In Continuum Engine, SQL must never be concatenated; all queries must be parameterized and co-located using Dapper + Npgsql.
  - The evidence specifies the required tools (Dapper + Npgsql) and the constraints for SQL (parameterized, co-located, never concatenated).
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script in Continuum.PostgreSql/Scripts/00_init/ or the row in Scripts/01_seed/; never add an update script, as DbUp journals by name and the dev database must be rebuilt to apply edits, and its data is disposable and dropped after extraction tests.
  - The evidence provides a complete set of instructions and reasoning for handling schema and seed changes.
- **FAIL** In Continuum Engine, existing update scripts get folded in and deleted when init scripts are edited to always build the current database. — wrong kind (should be Behaviour)
  - The evidence states that existing update scripts are folded in and deleted to ensure init scripts alone build the database.
- **PASS** In Continuum Engine, Temporal workflows are deterministic, and non-determinism is allowed only inside Activities.
  - The evidence explicitly defines the determinism constraints for Temporal workflows and Activities.
- **PASS** In Continuum Engine, clients never see Redis keys; they only see Gateway URLs and attach tokens.
  - The evidence describes what clients can and cannot see regarding Redis and Gateways.
- **PASS** In Continuum Engine, Gateways never call inference providers; only Workers execute inference.
  - The evidence defines the separation of duties between Gateways and Workers regarding inference.
- **PASS** In Continuum Engine, CommunityToolkit Span-based overloads are preferred for zero-copy with no intermediate byte arrays.
  - The evidence specifies the preference for Span-based overloads in CommunityToolkit for zero-copy performance.
- **PASS** In Continuum Engine, developers must write a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks comparing candidate approaches for new code touching hot paths or allocation-sensitive areas, using [MemoryDiagnoser] + [ShortRunJob] and committing the benchmark alongside the code for reproducibility.
  - The evidence outlines the requirement for benchmarking specific types of new code.
- **PASS** In Continuum Engine, parameters must be fitted on a balanced objective of recall and correct abstention, with invariant mechanisms applied as admissibility filters over the parameter grid rather than judging cells by eye.
  - The evidence provides specific instructions on parameter fitting and applying invariants.
- **FAIL** On 2026-09-21 in Continuum Engine, the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units. — wrong kind (should be Status)
  - The evidence provides a historical fact about a specific rejected configuration on a specific date.
- **PASS** In Continuum Engine, primary sources must be read directly; search summaries are not citations, and where a source cannot be read, the claim must be marked as secondary with an explanation so the recheck list exists when access arrives.
  - The evidence mandates reading primary sources and defines the procedure for unreadable ones.
- **FAIL** On 2026-09-21, four primary sources were worked from summaries due to no PDF text extractor being installed; after installing pdftotext -layout, the re-read overturned five claims, three about this codebase's own activation spec. — wrong kind (should be Status)
  - The evidence reports a specific historical incident regarding source reading and text extractors.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from worked examples or tutorial models.
  - The evidence specifies where architecture defaults must be sourced from.
- **PASS** In Continuum Engine, an evaluation corpus must not contain any documents describing the evaluation, as design docs, result tables, and journal entries about a harness score as gold when that harness searches them cause invisible inflation.
  - The evidence explains the restriction on evaluation corpora and the reasoning regarding inflation.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list.
  - The evidence explains why manual exclusion lists are ineffective.
- **PASS** In Continuum Engine, contamination must be enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence mandates a code-based enforcement mechanism to prevent contamination.

**Missed**
- pdftotext is available, and if a paper is not in docs/research/, it should be fetched using curl -sk.
- A results table in docs/research/memory/ overstated recall by 8 points for an entire session.
- ACT-R tutorial models use :rt −2, :ans 0.4, and :lf 0.63, while architecture defaults are 0.0, nil, and 1.0.
- Older suites in src/Benchmarks/ should be moved to src/Core/Utilities/Continuum.Benchmarks/ as they are touched.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** The three-phase lifecycle for client-side relay consumption is Connect → Run → Dispose.
  - The evidence explicitly defines the three-phase lifecycle, and the claim correctly incorporates the section context.
- **FAIL** In Continuum Engine, Channel<T> bridges transport callbacks into async processing. — wrong kind (should be Behaviour)
  - The evidence describes the function of Channel<T>, which is a behavior rather than a structural design detail.
- **PASS** In Continuum Engine, completion is determined by counting terminal events, without waiting for channel or transport close.
  - The evidence provides a direct instruction on how to handle completion, which is a rule.
- **PASS** In Continuum Engine, the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields.
  - The evidence describes the implementation requirements (interfaces and fields) for the connection owner, which is design.
- **FAIL** In Continuum Engine, send and receive are fully decoupled via Task.WhenAll, and neither blocks the other. — wrong kind (should be Behaviour)
  - The evidence describes how send and receive operations function relative to each other, which is a behavior.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **FAIL** In the .NET SDK, a [WorkflowSignal] method name with an Async suffix has the suffix stripped by the server, so SendPromptAsync registers as SendPrompt, and calling SignalAsync with the full name SendPromptAsync delivers the signal but silently drops it because no handler matches, leaving the workflow on WaitConditionAsync forever. — unsupported, unfaithful
  - The claim incorrectly attributes the stripping of the suffix to the server, whereas the evidence states it is done by the .NET SDK.
- **FAIL** In the .NET SDK, a query method name with an Async suffix has the suffix stripped by the server, so GetStateAsync registers as GetState. — unsupported, unfaithful
  - The claim incorrectly attributes the stripping of the suffix to the server, whereas the evidence states the same convention (as described for signals) applies to queries.
- **PASS** In Continuum Engine, signal and query names should always be defined as constants in a constants class (e.g., ChatConstants, AgentConstants) rather than hardcoded at call sites.
  - The claim accurately reflects the rule and the provided examples in the evidence.
- **FAIL** In Continuum Engine, AddTemporalClient must use the two-arg overload (connectionString, namespace) because the hosted worker expects the client to be fully configured via this path. — wrong kind (should be Rule)
  - The claim accurately states the requirement for AddTemporalClient and the reason provided in the evidence.
- **FAIL** In Continuum Engine, BackgroundServiceExceptionBehavior.Ignore means hosted services including the Temporal worker won't crash the host on failure and errors are only visible in logs; if the worker starts but never processes workflows, silent connection errors should be checked. — wrong kind (should be Behaviour)
  - The claim accurately captures the behavior of the exception behavior setting and the subsequent troubleshooting advice.
- **FAIL** In Continuum Engine, AddTemporalClient uses the two-arg overload (connectionString, namespace), enforced as a CHECK constraint on the amount column. — unsupported, unfaithful
  - The claim introduces a hallucinated detail about a CHECK constraint on an amount column which is not in the evidence.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence directly states to follow existing patterns, making the claim sound.
- **PASS** In Continuum Engine, comments are only needed to explain non-obvious behavior.
  - The evidence states no comments unless they explain non-obvious behavior, supporting the claim.
- **PASS** In Continuum Engine, primary constructors are used where the codebase does.
  - The evidence explicitly instructs to use primary constructors where the codebase does.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is required in `Core/` only.
  - The evidence states that ConfigureAwait(false) is for Core/ only, which supports the requirement.
- **PASS** In Continuum Engine, comments are simple, succinct, and only when needed.
  - The evidence explicitly describes comments as simple, succinct, and only when needed.
- **PASS** In Continuum Engine, a code comment should be one line unless one line genuinely will not do.
  - The evidence states a comment should be one line unless one line genuinely will not do.
- **PASS** In Continuum Engine, `<remarks>` should be reached for only for a trap that will cost someone an afternoon.
  - The evidence explicitly says to reach for <remarks> only for traps that cost an afternoon.
- **PASS** In Continuum Engine, code should not include history such as "was X until <date>", "renamed from", or what-it-used-to-be, as that is git's job and the journal's.
  - The evidence instructs not to include history and gives specific examples, supporting the claim.
- **PASS** In Continuum Engine, code comments should avoid restating the design doc, re-arguing a decision, or explaining what a rename touched, and should link the doc if the reader needs it.
  - The evidence explicitly forbids rationale essays and instructs to link the doc instead.
- **PASS** In Continuum Engine, code comments should comment the trap, not the code, and if the line reads plainly, nothing should be said.
  - The evidence states to comment the trap, not the code, and to say nothing if it is plain.
- **PASS** In Continuum Engine, a code comment is considered noise if the line reads plainly, such as `// Redis is the fast path` above a Redis call.
  - The evidence defines noise as a comment that is unnecessary because the line is plain.
- **PASS** In Continuum Engine, a doc comment longer than the thing it describes is always wrong, and should be cut or moved to a doc.
  - The evidence states that comments longer than the thing described are wrong and should be moved or cut.
- **FAIL** In Continuum Engine, the formatting section follows the comments rules in the coding guidelines. — unsupported
  - The evidence is just a section header and does not provide information about the sequence of sections.
- **PASS** In Continuum Engine, braces must always be used and never omitted, with single-line braces on the same line and multi-line braces on separate lines.
  - The evidence explicitly requires braces and details the formatting for single and multi-line statements.
- **PASS** In Continuum Engine, `ILogger<T>` must always be the first constructor or method parameter.
  - The evidence states that ILogger<T> is always the first parameter.
- **FAIL** In Continuum Engine, the SQL section follows formatting in the coding guidelines. — unsupported
  - The evidence is just a section header and does not establish a relationship between sections.
- **PASS** In Continuum Engine SQL code, `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence specifies where these specific fields should be placed.
- **PASS** In Continuum Engine SQL, each column in INSERT/UPDATE statements should be on its own line for clean diffs.
  - The evidence states that one column per line is required in INSERT/UPDATE for clean diffs.
- **PASS** In Continuum Engine SQL code, explicit anonymous types should be used for Dapper binding, and records/DTOs should never be passed directly.
  - The evidence instructs to use explicit anonymous types and avoid passing records/DTOs directly.
- **FAIL** In Continuum Engine, the JSONB section follows SQL in the coding guidelines. — unsupported
  - The evidence is just a section header and does not prove section ordering.
- **PASS** In Continuum Engine JSONB, constructor parameters are named `{Property}Json` (`string?`) for Dapper mapping.
  - The evidence explicitly defines the naming convention for constructor parameters in JSONB.
- **PASS** In Continuum Engine JSONB, computed typed properties deserialize once at construction.
  - The evidence describes how computed typed properties behave in the JSONB pattern.
- **PASS** In Continuum Engine JSONB, SQL aliases use `metadata AS MetadataJson`.
  - The evidence specifies the exact pattern used for SQL aliases in JSONB.
- **PASS** In Continuum Engine JSONB, writes bind back to the column name.
  - The evidence describes how writes work in the JSONB pattern.
- **PASS** In Continuum Engine, the repo never touches `System.Text.Json` for JSONB.
  - The evidence states the repository should never touch System.Text.Json.
- **FAIL** In Continuum Engine, the Cache section follows JSONB in the coding guidelines. — unsupported
  - The evidence is just a section header and does not support a claim about section order.
- **PASS** In Continuum Engine, caching should be extracted into reusable `static` helpers with `<T>`, with best-effort null on read failure, swallowed write failure, and logged warnings.
  - The evidence describes how caching should be implemented and its best-effort error handling.

**Missed**
- A <summary> tag is typically sufficient for a comment.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** The `_ref/` directory contains upstream reference repos synchronized via `scripts/sync-refs.ps1`. — wrong kind (should be Design)
  - The evidence describes the directory's contents and synchronization method, which matches the claim's assertion regarding its composition.
- **PASS** In Continuum Engine, the `_ref/` directory contains read-only reference material, and files under it must not be modified.
  - The evidence explicitly states that the material is read-only and instructs against modification, supporting the claim's assertion.
- **FAIL** In Continuum Engine, the full list and upstream sources for reference repos are in `docs/REFS.md`. — wrong kind (should be Behaviour)
  - The evidence indicates where specific information is located, which describes a behaviour of the documentation rather than a definition of a term.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The evidence states money is integer cents and should not be stored as a float, which the claim asserts.
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The evidence describes idempotent writes as carrying a key so that retried writes change nothing, which the claim asserts.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The evidence links integer cents to a CHECK constraint on the amount column, supporting the claim that the constraint enforces the rule.
- **PASS** In Continuum Engine, the project layout is referenced in docs/STRUCTURE.md.
  - The evidence shows the project layout is linked to docs/STRUCTURE.md, supporting the claim.
- **PASS** In Continuum Engine, reference repos are pointed to in docs/REFS.md.
  - The evidence shows reference repos are linked to docs/REFS.md, supporting the claim.
- **PASS** In Continuum Engine, local models are referenced in docs/models/LOCAL_LLM.md.
  - The evidence shows local models are linked to docs/models/LOCAL_LLM.md, supporting the claim.
- **PASS** In Continuum Engine, the architecture is referenced in docs/arch/MILESTONE_00.md.
  - The evidence shows the architecture is linked to docs/arch/MILESTONE_00.md, supporting the claim.

