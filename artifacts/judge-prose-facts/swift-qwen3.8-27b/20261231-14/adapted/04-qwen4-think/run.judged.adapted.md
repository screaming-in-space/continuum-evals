# Judgement — 1

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** In the Laws of the Context Store, precedence between Law Zero and the four laws must be handled precisely, because it is the part Asimov got wrong. — unsupported, unfaithful
  - The evidence says the point is worth being precise about and that Asimov got it wrong, but it does not state that precedence must be handled, so the claim adds a requirement.
- **PASS** Asimov's Zeroth Law said to protect humanity above protecting any individual.
  - The evidence explicitly defines Asimov's Zeroth Law as protecting humanity above protecting any individual, which matches the claim.
- **FAIL** Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good. — not atomic
  - The evidence states that the law was added as an upgrade and that it licensed robots to harm people, but the claim combines origin and consequence into one fact.
- **PASS** In the Laws of the Context Store, a spirit that can override rules is not a spirit.
  - The evidence directly says that a spirit that can override rules is not a spirit, which the claim repeats accurately.
- **PASS** In the Laws of the Context Store, a spirit that can override rules is a rule with unbounded scope.
  - The evidence identifies such a spirit as a rule with unbounded scope, which the claim states accurately.
- **PASS** In the Laws of the Context Store, a spirit that can override rules will be used to justify anything.
  - The evidence says that such a spirit will be used to justify anything, which the claim states accurately.
- **PASS** In the Laws of the Context Store, the four laws are binding.
  - The evidence states that the four laws are binding, which is exactly what the claim asserts.
- **PASS** Law Zero never authorises breaking one of the four laws.
  - The evidence says Law Zero never authorises breaking one, and the context identifies that one as one of the four laws.
- **PASS** Law Zero governs the space that the four laws do not reach.
  - The evidence states that Law Zero governs the space the laws do not reach, which the claim restates accurately.
- **PASS** If Law Zero's spirit ever seems to require violating one of the four laws, that is a signal the law is wrong and should be amended deliberately, in the open.
  - The evidence gives the same conditional diagnosis and open amendment requirement, and the claim faithfully includes that subset.
- **PASS** In the Laws of the Context Store, a law that Law Zero's spirit seems to require violating must never be circumvented in the name of a higher good.
  - The evidence says such a law is never to be circumvented in the name of a higher good, which the claim states accurately.

**Missed**
- The part Asimov got wrong is worth being precise about.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** Under the Context Store's Second Law — Reachability, no claim may be made permanently unretrievable, except where the First Law's cascade removes the claim entirely at a user's request.
  - The quoted law states exactly this prohibition and exception, so the claim is sound.
- **FAIL** Under the Context Store's Second Law — Reachability, the sole exception is where the First Law's cascade removes the claim entirely at a user's request. — unsupported, unfaithful
  - The evidence names an exception to the law but does not state that it is the only, or sole, exception.
- **PASS** Under the Context Store's Second Law — Reachability, preservation without reachability is a sealed vault: the claim is kept but cannot be reached.
  - The quote defines preservation without reachability as a sealed vault, and the claim’s gloss unpacks the terms without adding a new condition.
- **PASS** Under the Context Store's Second Law — Reachability, a claim that cannot be retrieved has been deleted in every sense that matters.
  - The claim restates the sentence defining an unretrievable claim as effectively deleted.
- **FAIL** Under the Context Store's Second Law — Reachability, preservation is not enough, because a claim that cannot be retrieved has been deleted in every sense that matters. — unsupported, unfaithful
  - The evidence says an unretrievable claim is deleted, but it does not state the added normative conclusion that preservation is not enough.
- **PASS** Under the Context Store's Second Law — Reachability, a `β` floor inside the base-level log `B_i` keeps activation asymptoting, never letting it run to −∞.
  - The table row identifies a β floor in B_i as the enforcement making activation asymptote and not run to −∞.
- **PASS** Under the Context Store's Second Law — Reachability, the `β` floor that keeps activation asymptoting lives inside the base-level log `B_i`.
  - The table row locates the β floor in B_i and links it to asymptoting activation, supporting the design claim.
- **PASS** Under the Context Store's Second Law — Reachability, the ceiling at `ceiling(i)` is `min(raw, ceiling)`.
  - The table row states the ceiling value is min(raw, ceiling) at ceiling(i), so the definition is supported.
- **FAIL** Under the Context Store's Second Law — Reachability, the ceiling `min(raw, ceiling)` caps how high a claim goes and never pushes it below τ. — wrong kind (should be Behaviour)
  - The table row states the ceiling caps height and never pushes below τ, which the claim restates.
- **PASS** Under the Context Store's Second Law — Reachability, the ceiling that caps a claim's rise and never pushes it below τ is enforced at `ceiling(i)`.
  - The table row locates the capping ceiling enforcement at ceiling(i), supporting the design claim.
- **PASS** Under the Context Store's Second Law — Reachability, candidate generation is unthresholded and union-based so that a dormant claim still reaches scoring.
  - The table row states unthresholded union-based candidate generation lets dormant claims reach scoring.
- **PASS** Under the Context Store's Second Law — Reachability, the unthresholded, union-based candidate generation is described in RECALL_AND_ACTIVATION §3.
  - The table row links the candidate-generation mechanism to RECALL_AND_ACTIVATION §3, so the description location is supported.
- **PASS** Under the Context Store's Second Law — Reachability, an unthresholded deliberate-search path exists alongside gated recall.
  - The table row states that an unthresholded deliberate-search path exists alongside gated recall.
- **PASS** Under the Context Store's Second Law — Reachability, the unthresholded deliberate-search path that exists alongside gated recall is `SearchCorpusAsync`.
  - The table row identifies SearchCorpusAsync as the location of the unthresholded deliberate-search path.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability

- **PASS** Under the Context Store's Third Law — Contestability, any claim may be contradicted by any author.
  - The evidence states the rule directly, and the heading supplies the Contestability law context.
- **PASS** Under the Context Store's Third Law — Contestability, contradiction is always surfaced and never silently resolved.
  - The evidence directly states that contradiction is always surfaced and never silently resolved.
- **PASS** Under the Context Store's Third Law — Contestability, a correction competes on at least equal footing with what it corrects.
  - The evidence directly states the equal-footing requirement for corrections.
- **PASS** Under the Context Store's Third Law — Contestability, weakness is surfaced on the same terms as contradiction.
  - The evidence directly states that weakness is surfaced on the same terms as contradiction.
- **PASS** Under the Context Store's Third Law — Contestability, a claim that is thin, ungrounded, unexamined or of unknown currency must be presented as such.
  - The evidence directly states the presentation requirement for thin, ungrounded, unexamined, or unknown-currency claims.
- **PASS** Reachability without contestability means the dominant view can be found but never displaced.
  - The evidence defines the stated consequence of reachability without contestability as finding but never displacing the dominant view.
- **PASS** Under the Context Store's Third Law — Contestability, contradiction is enforced by `CONTRADICTS` edges, with retrieval returning both sides flagged `Contested`, at R4.
  - The table row gives the CONTRADICTS-edge enforcement and R4 location, with the heading identifying the subject as contestability.
- **PASS** Under the Context Store's Third Law — Contestability, `EntryKind.Correction` inherits at minimum the band of what it corrects, enforced at `ceiling(i)`.
  - The table row states the inheritance rule for EntryKind.Correction and its ceiling(i) location.
- **PASS** Under the Context Store's Third Law — Contestability, supersession requires a superseding entry that is itself scored by the same rules, enforced at R5.
  - The table row states the supersession requirement and its R5 location.
- **PASS** Under the Context Store's Third Law — Contestability, corroboration requires independent authors, enforced at R3.
  - The table row states the independent-author requirement and R3 location, while the claim omits only the stated reason.
- **PASS** Corroboration requires independent authors under the Context Store's Third Law — Contestability so that contestation cannot be drowned by volume.
  - The table row states the independent-author requirement, its reason, and R3 location.
- **PASS** Under the Context Store's Third Law — Contestability, concreteness deficits are computed and returned with every result, enforced at R7.
  - The table row states that concreteness deficits are computed and returned with every result, at R7.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the Context Store, not everything is equally replaceable.
  - The evidence states that not everything in the store is equally replaceable, which is exactly what the claim asserts.
- **PASS** The Four Laws treat everything in the Context Store as if it were equally replaceable.
  - The evidence says the Four Laws treat the store as if it were equally replaceable, matching the claim.
- **PASS** In the Context Store, content is divided into three tiers according to what survives a rebuild.
  - The evidence introduces three tiers categorized by what survives a rebuild, which the claim restates.
- **FAIL** In the Context Store's tiers, Derived content is entries and corpus chunked from an ingested document. — unfaithful
  - The evidence gives entries and corpus chunked from an ingested document as an example of Derived, not a full definition of all Derived content.
- **FAIL** Derived content in the Context Store is reproducible: re-ingesting the ingested document reproduces it. — wrong kind (should be Behaviour)
  - The evidence marks Derived content as reproducible and gives re-ingesting the document as the reproduction method.
- **FAIL** In the Context Store's tiers, Witnessed content is a claim extracted from a conversation or a directly typed assertion. — unfaithful
  - The evidence gives a claim extracted from a conversation or a directly typed assertion as an example of Witnessed, not a full definition of all Witnessed content.
- **PASS** Witnessed content in the Context Store is not reproducible, because the moment happened once.
  - The evidence says Witnessed content is not reproducible and gives the reason that the moment happened once.
- **PASS** In the Context Store's tiers, Adjudicated content consists of judgements such as *this supersedes that*, *these two are the same*, *this source is unreliable*, and *this claim is wrong*.
  - The evidence lists those judgement examples for Adjudicated content, and the claim uses “such as” without asserting exhaustiveness.
- **PASS** Adjudicated content in the Context Store is never reproducible, because it is human judgement.
  - The evidence says Adjudicated content is never reproducible because it is human judgement.
- **PASS** Derived content in the Context Store is cheap.
  - The evidence directly states that Derived content is cheap.
- **PASS** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence says you purge and rebuild Derived content whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
- **PASS** Derived content in the Context Store can be purged and rebuilt freely.
  - The evidence says you should be able to purge and rebuild Derived content freely, so the claim that it can be done freely is a weaker restatement.
- **PASS** Adjudications in the Context Store are the opposite of Derived content: they are not cheap and not rebuildable.
  - The evidence says adjudications are the opposite of the preceding description of Derived content as cheap and rebuildable, so the claim’s elaboration follows.
- **FAIL** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do. — not standalone
  - The evidence says adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, but the claim omits the Context Store scope.
- **FAIL** Nothing regenerates adjudications in the Context Store. — wrong kind (should be Behaviour)
  - The evidence says nothing regenerates adjudications, and the claim correctly places that in the Context Store.
- **FAIL** Storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence directly states that storing adjudications with regenerable content makes every purge risk destroying the only irreplaceable thing in the system.
- **PASS** Adjudications live apart from regenerable content, in `context_adjudications`, outside the purge path.
  - The evidence says adjudications live apart in `context_adjudications`, outside the purge path.
- **PASS** The `context_adjudications` table is append-only.
  - The evidence explicitly describes `context_adjudications` as append-only.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild of the Context Store mints new `entry_id` values, so any judgement referencing an old `entry_id` dangles.
  - The evidence states that a purge-and-rebuild mints new entry_id values and that judgements referencing one dangle, so the claim is a faithful restatement with the implied “old” entry_id.
- **PASS** In the Context Store's adjudication record, adjudications anchor on content hash plus source path plus section path, not on `entry_id`.
  - The section’s heading and the quoted sentence together establish that adjudications anchor on content hash, source path, and section path rather than on entry_id.
- **PASS** Adjudications anchor on content hash plus source path plus section path because that identity is one a rebuild reproduces when the underlying material is unchanged.
  - The evidence gives the reproducible-identity property as the reason, via “therefore,” for anchoring on content hash, source path, and section path.
- **PASS** In the Context Store's adjudication record, when the material has changed the adjudication's anchor fails to resolve, loudly.
  - The evidence directly says that when the material has changed, the anchor fails to resolve loudly, so the claim is a sound behaviour statement.
- **PASS** In the Context Store's adjudication record, an anchor that fails to resolve loudly because the material has changed is treated as correct rather than unfortunate.
  - The evidence says “That is correct rather than unfortunate” about the loud failure after material change, so the claim’s “treated as” is an acceptable paraphrase of the stated stance.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence states that a neuromancer’s judgement does not automatically transfer to a rewritten paragraph and gives the stated reason.
- **PASS** In the Context Store's adjudication record, a dangling adjudication becomes a queue item reading "this judgement has lost its target, re-examine it", which is the honest outcome.
  - The evidence directly says a dangling adjudication becomes that queue item and calls it the honest outcome, so the claim is faithful.
- **FAIL** In the Context Store's adjudication record, a dangling adjudication is never silently re-applied, because silently re-applying it would be fabrication. — unsupported, unfaithful
  - The evidence only says that silently re-applying would be fabrication, not that a dangling adjudication is never re-applied, so the claim adds a universal prohibition the text does not state.
- **FAIL** In the Context Store's adjudication record, a dangling adjudication is never silently dropped, because silently dropping it would be loss. — unsupported, unfaithful
  - The evidence only says that silently dropping would be loss, not that a dangling adjudication is never dropped, so the claim adds a universal prohibition the text does not state.

**Missed**
- Silently re-applying a dangling adjudication would be fabrication.
- Silently dropping a dangling adjudication would be loss.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **PASS** Tier 1 enforcement, making a violation structurally impossible, is cheaper and stronger than any check.
  - The evidence says the approach is cheaper and stronger than any check, and the heading identifies it as Tier 1 structural impossibility, so the claim is sound.
- **PASS** The examples of Tier 1 enforcement follow directly from the laws.
  - The quoted sentence states that examples follow directly from the laws, and the heading supplies the Tier 1 enforcement context, so the claim is sound.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The evidence directly states that IContextRepo has no delete outside the GDPR cascade, matching the claim.
- **FAIL** The First Law cannot be violated through the repository because IContextRepo has no method that deletes. — unsupported, unfaithful
  - The evidence says there is no method that does the violation, not that IContextRepo has no delete method at all, so the claim overgeneralizes by dropping the GDPR-cascade exception.
- **FAIL** Recall returns a RecallResult, never a bare IReadOnlyList<ContextEntry>. — wrong kind (should be Behaviour)
  - The evidence directly states that Recall returns RecallResult rather than a bare IReadOnlyList<ContextEntry>, so the claim is sound.
- **FAIL** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about. — not standalone
  - The evidence supports the rule and rationale, but the claim includes the pronoun "it" and therefore is not fully standalone.
- **FAIL** The disclosure comes attached to the thing it discloses about. — not standalone, wrong kind (should be Design)
  - The quoted fragment states that disclosure is attached to the thing it discloses about, but the claim leaves a pronoun and frames the fragment as a standalone definition.
- **FAIL** Scoring returns an ActivationTrace, never a bare double. — wrong kind (should be Behaviour)
  - The evidence directly states that Scoring returns ActivationTrace rather than a bare double, so the claim is sound.
- **FAIL** An unexplainable ranking is not representable. — wrong kind (should be Design)
  - The evidence states that an unexplainable ranking is not representable, which the claim faithfully reports.
- **PASS** ContextLineage is init-only.
  - The evidence directly states that ContextLineage is init-only, so the claim is sound.
- **FAIL** Append-only is a property of the ContextLineage type, not a convention. — wrong kind (should be Design)
  - The evidence, in context, identifies the type as ContextLineage and states that append-only is a type property rather than a convention, so the claim is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Suppressions are claims

- **FAIL** Under the Context Store's laws, a linter that cannot be suppressed gets disabled wholesale, which is worse than not having the linter at all. — wrong kind (should be Behaviour)
  - The evidence states exactly that an unsuppressible linter is disabled wholesale and that is worse than having no linter, so the consequence is supported but is a behavior statement rather than a rule.
- **FAIL** Under the Context Store's laws, a linter that can be suppressed only with a written justification turns every suppression into an artifact. — wrong kind (should be Behaviour)
  - The evidence says a linter that allows suppression only with written justification turns each suppression into an artifact, which is a behavioral consequence, not a design fact.
- **FAIL** In the Context Store's laws, a suppression is allowed only with a written justification. — unsupported, unfaithful
  - The evidence only describes a linter whose suppressions require a written justification; it does not state a normative rule that all suppressions are allowed only with such a justification.
- **PASS** The pragma comment carrying a justification is a claim about why a Context Store law was set aside.
  - The evidence identifies that pragma comment as a claim about why a law was set aside, so the definitional claim is supported.
- **FAIL** A suppression's justification comment is attributed by `git blame`, preserved in history, and contestable in review. — not atomic
  - The evidence gives the comment as attributed by git blame, preserved in history, and contestable in review, but combines three separate properties in one fact.
- **FAIL** Under the Context Store's laws, suppressions are subject to the same treatment as everything else in the store. — wrong kind (should be Design)
  - The evidence directly states suppressions receive the same treatment as everything else in the store, which is a design principle rather than a mandatory rule.
- **FAIL** The recurring move in the Context Store's enforcement is to not try to prevent the thing but to make the thing leave a mark. — wrong kind (should be Design)
  - The evidence describes the recurring move as making the thing leave a mark rather than preventing it, which is a design principle, not a decision between documented alternatives.
- **PASS** Today none of the suppression-as-claim mechanism under the Context Store's laws is built.
  - The evidence's present-tense “none of this is built” supports a current-status claim, and the subject is sufficiently identified.
- **PASS** The unbuilt suppression mechanism under the Context Store's laws is all ordinary Roslyn work.
  - The evidence says all of it is ordinary Roslyn work, which supports the claim about the unbuilt mechanism's implementation basis.
- **PASS** Making suppressions leave a mark is described as the most direct way to stop the Context Store's laws from being a document nobody reads.
  - The evidence calls the described mechanism the most direct way to stop the laws from becoming an unread document, which supports the purpose claim.

**Missed**
- In the Context Store, suppressions are claims.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **FAIL** The Context Store's threat model is explicit about which parties are currently hard to tamper with because the answer is changing. — unsupported, unfaithful, wrong kind (should be Purpose)
  - The evidence only says that being explicit is worth doing because the answer is changing, not that the threat model already is explicit.
- **PASS** Today, in the Context Store, the reasoner is a partial check.
  - The quoted sentence directly says the reasoner is today a partial check, and the claim preserves that status and qualifier.
- **FAIL** A hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Status)
  - The evidence exactly states that a hosted frontier model is a party the operator cannot silently modify, so the claim is sound, but it describes a current property rather than behaviour.
- **PASS** If the Context Store is captured but the model is not, the model can notice — decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence gives the same conditional and the same two model responses as the claim.
- **FAIL** A model that is not captured provides a genuine, if accidental, separation of powers over the captured Context Store. — unfaithful
  - The section supports a separation only in the specific case where the store is captured and the hosted frontier model is not, so the claim overgeneralizes to any uncaptured model.
- **PASS** In the Context Store, the reasoner's status as a partial check is temporary.
  - The immediate context makes clear that “it is temporary” refers to the reasoner’s status as a partial check.
- **PASS** Local models are already viable as the reasoner for the Context Store and will only get easier to run well.
  - The evidence says local models are already viable in this context and will become easier to run well, which matches the claim.
- **PASS** LM Studio is the default provider for the Context Store's model.
  - The evidence explicitly identifies LM Studio as the default provider, and the section context makes the Context Store subject clear.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The claim repeats the quoted capability of a locally-run model without adding a condition or strengthening the assertion.
- **PASS** Once a locally-run model can be edited to confabulate, the operator controls both the record and the reasoner and the separation of powers is gone.
  - The evidence says that once the locally-run model can be made to confabulate, the operator controls both record and reasoner and the separation disappears.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The quoted sentence is an explicit prohibition and the claim preserves its scope.
- **FAIL** In the Context Store, enforcement that leans on "the LLM will notice" evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence states the conditional consequence of relying on model noticing, so the claim is faithful, but it is a behaviour statement rather than a rule.
- **FAIL** The fact that enforcement leaning on the model evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer. — wrong kind (should be Decision)
  - The evidence calls the prior point the strongest argument for keeping the Four Laws mechanical and in the data layer, and the claim omits the additional Law Zero clause without changing the rest.
- **FAIL** Law Zero is meant to be a correspondence property rather than a judgement the model is asked to make. — unfaithful, wrong kind (should be Design)
  - The evidence supports Law Zero being a correspondence property in the design argument, but the claim adds “is meant to be,” which is an intent formulation not stated in the quote.
- **PASS** The durable defence in the Context Store is tamper-evidence, not incorruptibility.
  - The quoted sentence directly makes the design choice between tamper-evidence and incorruptibility and selects tamper-evidence.
- **PASS** Two tamper-evidence mechanisms are named for the Context Store and neither is built.
  - The immediately preceding sentence identifies the two mechanisms as tamper-evidence mechanisms, and the quote states that neither is built.
- **PASS** The first tamper-evidence mechanism named for the Context Store is hash-chained lineage.
  - The bullet list names hash-chained lineage as the first of the two mechanisms.
- **PASS** In hash-chained lineage, each `context_lineage` row carries a hash of its predecessor.
  - The evidence exactly states the structural property of each context_lineage row in hash-chained lineage.
- **PASS** With hash-chained lineage, retroactive edits stop being silent, because the chain breaks.
  - The evidence says retroactive edits stop being silent and that the chain breaks, which the claim renders as the explanatory reason without adding new content.
- **FAIL** Under hash-chained lineage an operator can still change the audit, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence says the operator can still change the audit but not invisibly under this mechanism, which is a behavioural consequence rather than a present status.
- **PASS** The second tamper-evidence mechanism named for the Context Store is model identity as provenance.
  - The bullet list names model identity as provenance as the second mechanism.
- **PASS** `AuthorKind.Agent` should record which model and which version asserted a claim, not merely "an agent".
  - The evidence explicitly says AuthorKind.Agent should record which model and version, not merely “an agent.”
- **PASS** With model identity as provenance, a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together.
  - The evidence states the same result of model identity as provenance: visible discontinuity and distinguishable before-and-after assertions.
- **PASS** Hash-chained lineage and model identity as provenance are both cheap additions to `context_lineage`.
  - The evidence says both mechanisms are cheap additions to context_lineage, and the claim preserves that design fact while omitting the append-only clause.
- **PASS** `context_lineage` is already append-only.
  - The evidence explicitly states that context_lineage is already append-only.
- **FAIL** Neither hash-chained lineage nor model identity as provenance prevents capture; both make capture legible afterwards. — wrong kind (should be Behaviour)
  - The evidence says neither mechanism prevents capture and both make it legible afterwards, which describes what they do rather than what is true today.
- **FAIL** Making capture legible afterwards is the only category of defence that survives the operator being the adversary. — wrong kind (should be Purpose)
  - The evidence calls making capture legible afterwards the only defensive category that survives an adversarial operator, which is a rationale for the chosen defence approach rather than a decision between named alternatives.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** In Continuum Engine's Context Store laws, where two laws conflict, the law with the lower number wins.
  - The evidence states the conflict rule directly, and the claim restates it without adding anything new.
- **FAIL** In Continuum Engine, the precedence rule that the lower-numbered law wins handles only the ordering of conflicting laws. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence says the rule handles ordering, but it does not state the exclusivity of “only” or repeat the lower-numbered rule, so the claim overstates the support.
- **FAIL** The Context Store's precedence rule does not handle cases where every available option violates something and refusing to choose is itself a choice with consequences. — wrong kind (should be Behaviour)
  - The evidence explicitly says the rule does not handle the described harder shape, which is exactly what the claim asserts.
- **PASS** Restraint-only ethics have nothing to say about cases where every available option violates something and refusing to choose is itself a choice with consequences.
  - The evidence states that restraint-only ethics have nothing to say about the referenced harder cases, matching the claim’s scope.
- **PASS** The "Do no harm" principle assumes that a null action exists.
  - The evidence directly states that the Do no harm principle assumes a null action exists, and the claim repeats it as a definition.
- **PASS** The trolley problem is the standing counterexample to the assumption that a null action exists.
  - The evidence calls the trolley problem the standing counterexample, and the preceding section sentence ties it to the null-action assumption.
- **PASS** Continuum Engine has genuine trolley cases, not hypotheticals, on paths that execute on every request.
  - The evidence says this system has genuine trolley cases that are paths executing on every request, and the claim identifies the system as Continuum Engine.
- **PASS** In the Context Store's trolley cases, the lever for the Context budget case is that including entry A means excluding entry B.
  - The table row gives the Context budget lever as including entry A means excluding entry B, which the claim restates.
- **PASS** In the Context Store's Context budget case there is no null action, because injecting nothing is also a choice, and usually the worse one.
  - The table row gives the Context budget no-null-action reason as injecting nothing is also a choice and usually worse, matching the claim.
- **PASS** In the Context Store's trolley cases, the lever for the Retention window case is that pruning old reference events destroys record.
  - The table row gives the Retention window lever as pruning old reference events destroys record, which the claim restates.
- **PASS** In the Context Store's Retention window case there is no null action, because unbounded growth makes the store unusable, which loses everything.
  - The table row gives the Retention window no-null-action reason as unbounded growth making the store unusable, matching the claim.
- **PASS** In the Context Store's trolley cases, the lever for the Erasure request case is that honouring the request destroys the record.
  - The table row gives the Erasure request lever as honouring it destroys the record, which the claim restates.
- **PASS** In the Context Store's Erasure request case there is no null action, because refusing the request harms the person, and retaining by default is a decision, not neutrality.
  - The table row gives the Erasure request no-null-action reason as refusing harms the person and retaining by default is a decision, matching the claim.
- **PASS** In the Context Store's trolley cases, the lever for the Contested claim under budget case is that surfacing one side may be worse than surfacing neither.
  - The table row gives the Contested claim under budget lever as surfacing one side may be worse than surfacing neither, which the claim restates.
- **PASS** In the Context Store's Contested claim under budget case there is no null action, because omitting both sides also removes the disagreement from view.
  - The table row gives the Contested claim under budget no-null-action reason as omitting both removes the disagreement from view, matching the claim.
- **PASS** In the Context Store's trolley cases, the lever for the Retrieval noise (`ε`) case is accepting occasional retrieval failure.
  - The table row gives the Retrieval noise lever as accepting occasional retrieval failure, which the claim restates.
- **PASS** In the Context Store's Retrieval noise (`ε`) case there is no null action, because determinism entrenches the ranking's own bias, as RECALL_AND_ACTIVATION §10 states.
  - The table row gives the Retrieval noise no-null-action reason as determinism entrenching the ranking’s bias with a citation to RECALL_AND_ACTIVATION §10, matching the claim.
- **PASS** In Continuum Engine, assembly is structurally a trolley problem.
  - The evidence directly states that assembly is structurally a trolley problem, and the claim names the system context.
- **PASS** In Continuum Engine, every context is a decision about what to omit.
  - The evidence directly states that every context is a decision about what to omit, and the claim restates it.
- **FAIL** The Second Law of the Context Store exists to prevent omission, which is the exact harm assembly's decision about what to omit causes. — unsupported, unfaithful
  - The evidence states that omission is the exact harm the Second Law exists to prevent, but it does not state that assembly’s decision causes that omission, so the claim adds a causal relation.
- **PASS** The Context Store's laws are in tension with the operational reality of the system on every single request.
  - The evidence directly states that the laws are in tension with operational reality on every single request, which the claim restates.
- **FAIL** Pretending that the Context Store's laws are not in tension with operational reality would make those laws decorative. — wrong kind (should be Behaviour)
  - The evidence says pretending otherwise would make the laws decorative, and the preceding sentence identifies otherwise as denying the stated tension.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **PASS** The resolution rule of Precedence has three steps, and they apply in order.
  - The evidence states “Three steps, in order,” and the claim asserts exactly that structure for the resolution rule.
- **PASS** In the resolution rule of Precedence, the three ordered steps replace "do no harm" where harm is forced.
  - The evidence says the three ordered steps replace “do no harm” where harm is forced, so the claim is a sound substitution decision.
- **PASS** Step 1 of the resolution rule of Precedence is to prefer the reversible harm.
  - The step heading explicitly states “Prefer the reversible harm,” so the claim names the first step accurately.
- **FAIL** Omitting an entry from one context is reversible because the next turn can include the entry. — wrong kind (should be Behaviour)
  - The evidence gives next-turn inclusion as the reason omission is reversible, matching the claim’s asserted mechanism.
- **FAIL** Deleting a row is not reversible. — not standalone, wrong kind (should be Behaviour)
  - The elliptical evidence continues the previous reversibility predicate, but the claim omits the system context needed to stand alone.
- **FAIL** Pruning an event is not reversible. — not standalone, wrong kind (should be Behaviour)
  - The elliptical evidence continues the previous reversibility predicate, but the claim omits the system context needed to stand alone.
- **PASS** Where the choice is between a loss that can be undone and one that cannot, the reversible loss must be taken, even when it is larger in the moment.
  - The imperative “take the reversible one” makes the reversible-loss choice obligatory, so the rule is supported.
- **PASS** The principle of preferring the reversible harm is already load-bearing elsewhere in the design.
  - The evidence explicitly says the principle is already load-bearing elsewhere in the design, so the status claim is supported.
- **PASS** In the design, decay is a view rather than a write.
  - The evidence states decay is a view rather than a write, exactly as claimed.
- **PASS** In the design, supersession appends rather than deletes.
  - The evidence states supersession appends rather than deletes, exactly as claimed.
- **PASS** Precedence makes the principle of preferring the reversible harm explicit as the tiebreaker.
  - The evidence says Precedence makes the reversible-harm principle explicit as the tiebreaker, so the claim is faithful.
- **PASS** Step 2 of the resolution rule of Precedence is to make the choice visible and never to omit silently.
  - The step-2 heading states “Make the choice visible. Never omit silently,” matching the claim.
- **PASS** The system cannot decide which side of a trolley case is better.
  - The evidence states the system cannot decide which trolley-case side is better, so the status limitation is supported.
- **FAIL** The system can refuse to hide that it pulled the lever. — not standalone
  - The evidence gives the refusal capability, but the claim retains an anaphoric pronoun in “it pulled the lever.”
- **PASS** An assembly that omits must say so, reporting how many candidates cleared threshold, how many were included, and on what ordering.
  - The evidence requires an omitting assembly to disclose candidate counts, included counts, and ordering, so the rule is supported.
- **PASS** A pruning pass must record what the pruning pass pruned.
  - The evidence requires a pruning pass to record what it pruned, and the claim replaces the pronoun with the subject.
- **FAIL** The step-2 requirement to make the choice visible is Law Zero as a correspondence property doing its actual work. — wrong kind (should be Definition)
  - The evidence identifies the visibility principle as Law Zero as a correspondence property doing its actual work, supporting the identification.
- **FAIL** If something was lost, representing the result as complete is a misrepresentation of what is held. — wrong kind (should be Definition)
  - The evidence states that representing a loss as complete is a misrepresentation of what is held, so the conditional definition is supported.
- **PASS** Step 3 of the resolution rule of Precedence is that where the harm is irreversible and forced, the system escalates rather than decides.
  - The step-3 heading states that irreversible forced harm requires escalation rather than deciding, so the rule is supported.
- **PASS** The system does not get to make an unrecoverable choice unilaterally.
  - The evidence directly states the system may not make an unrecoverable choice unilaterally, so the rule is supported.
- **PASS** The system gets to demand an unrecoverable decision from explicit configured policy, or from the neuromancer.
  - The evidence says the system can demand the choice from configured policy or the neuromancer, so the claim is faithful.
- **PASS** An irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The evidence directly states the silent-heuristic irreversible decision is the worst outcome because it is unrecoverable and unattributed.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, if something does not work end to end, it is not finished.
  - The heading states exactly this end-to-end completion rule, and the claim asserts it without adding anything.
- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the rule that if something does not work end to end it is not finished.
  - The evidence says every Definition of Done ends with that item, and the heading identifies the item as the end-to-end rule.
- **PASS** In Continuum Engine, no other item substitutes for the end-to-end item in a Definition of Done.
  - The evidence explicitly says no other item substitutes for the end-to-end item.
- **PASS** In Continuum Engine, a change is not done merely because it is built, compiles, or its tests pass.
  - The evidence lists built, compiling, and passing tests as not done, supporting the claim that these alone do not make a change done.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence gives the same meaning of done, requiring real-path exercise and inspected correct results.
- **PASS** In Continuum Engine, every plan's last step is the proof of the change.
  - The evidence says every plan's last step is the proof, and the section context makes the proof about the change.
- **PASS** In Continuum Engine, the plan's proof is carried out by launching the change as the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The evidence specifies launching it as the AppHost or Console command, or running real-path integration tests, which is the proof.
- **PASS** In Continuum Engine, the result of the proof must be shown.
  - The evidence instructs to show the result after the proof step.
- **FAIL** In Continuum Engine, once a change is proven, it must be closed out. — not standalone
  - The section's sequence supports closing out after proof, but the claim uses the pronoun 'it' for the subject.
- **PASS** When closing out a change in Continuum Engine, the documentation the change affects must be updated, including each touched project's `README.md`.
  - The evidence requires updating the affected documentation, including each touched project's README.md.
- **PASS** When closing out a change in Continuum Engine, `docs/arch/FINDINGS.md` must be updated with what is complete.
  - The evidence requires updating docs/arch/FINDINGS.md with what is complete.
- **PASS** When closing out a feature in Continuum Engine, the feature's journal entry must be updated.
  - The evidence requires updating the feature's journal entry as part of closeout.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The evidence states that there is one journal entry per feature per day.
- **PASS** In Continuum Engine, the journal entries are in `docs/journal/JOURNAL.md`.
  - The evidence points to docs/journal/JOURNAL.md for the journal entries, supporting their location there.
- **PASS** In Continuum Engine, performance must be measured rather than assumed, a rule added on 2026-09-25.
  - The heading names the rule and its added date, and the benchmark context makes the measurement about performance.
- **PASS** In Continuum Engine, a core critical feature has a BenchmarkDotNet benchmark of its functions.
  - The evidence states that a core critical feature has a BenchmarkDotNet benchmark of its functions.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark that runs from the Console.
  - The evidence states that a whole flow too complex for BenchmarkDotNet has a Console-run end-to-end benchmark.
- **FAIL** In Continuum Engine, all benchmark code lives in one project, `src/Core/Utilities/Continuum.Benchmarks`. — wrong kind (should be Design)
  - The evidence states that all benchmark code lives in one project, which is a layout/location fact rather than a normative rule.
- **FAIL** In Continuum Engine, the Console only parses, composes and prints. — wrong kind (should be Behaviour)
  - The evidence states what the Console does and limits that behaviour, so it is best read as behaviour.
- **PASS** In Continuum Engine, benchmark results are checked in — `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark — so they can't be lost again.
  - The evidence says results are checked in in the named files and gives the reason that they can't be lost again.
- **PASS** In Continuum Engine, benchmark results are checked in as `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark.
  - The evidence says results are checked in in the named files, and the claim omits only the reason.
- **PASS** In Continuum Engine, a benchmark run's files go to `docs/benchmarks/<benchmark>/<runtime>/`, for example `durable-inference/vllm/`.
  - The evidence gives the destination for a benchmark run's files and includes the named example.
- **PASS** In Continuum Engine, a benchmark run's raw data is moved to `../thread-unsafe` for analysis.
  - The evidence says raw data is moved to ../thread-unsafe for analysis.
- **PASS** In Continuum Engine, each benchmark's `RESULTS.md`, summary and note stays in `docs/benchmarks`.
  - The evidence says each RESULTS.md, summary, and note stays in the benchmark results area, and the claim states a less specific true location.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence states that a benchmark may be deferred when the user asks.
- **PASS** In Continuum Engine, a missing benchmark goes into `docs/arch/FINDINGS.md`, so it is never silently skipped.
  - The evidence says a missing benchmark goes into FINDINGS.md so it is never silently skipped.
- **PASS** In Continuum Engine, a benchmark study follows `docs/benchmarks/BRIEF.md`.
  - The evidence says a benchmark study follows docs/benchmarks/BRIEF.md.
- **PASS** In a Continuum Engine benchmark study, settings must be matched and every difference written down before the first run.
  - The evidence lists matching settings and writing down every difference before the first run as part of the benchmark study.
- **PASS** In a Continuum Engine benchmark study, every address is pinned to an IP.
  - The evidence lists every address pinned to an IP as part of the benchmark study.
- **PASS** In a Continuum Engine benchmark study, each runtime is alone on the card.
  - The evidence lists each runtime alone on the card as part of the benchmark study.
- **PASS** In a Continuum Engine benchmark study, loggers run throughout.
  - The evidence lists loggers running throughout as part of the benchmark study.
- **PASS** In a Continuum Engine benchmark study, every run is kept.
  - The evidence lists every run kept as part of the benchmark study.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in `LOCAL_LLM.md`.
  - The evidence requires anything touching a model to pass the four LOCAL_LLM.md conditions.
- **PASS** In Continuum Engine, the four conditions for anything touching a model are preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence lists the four conditions exactly as the claim states them.
- **PASS** In Continuum Engine, if something could not be run end to end, that must be said.
  - The evidence says that if it could not be run end to end, say so.
- **PASS** In Continuum Engine, something that could not be run end to end is reported as unfinished, stating what was not run, why, and what it would take.
  - The evidence says to report it as unfinished with what was not run, why, and what it would take.
- **PASS** In Continuum Engine, "most of it" is never rounded up to "done".
  - The evidence says never round 'most of it' up to 'done', and the quoted phrase is self-contained.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence states that a component with no callers is not a working system.

**Missed**
- The section's title says the Definition of Done is above every other rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** Under Continuum Engine's Layer Isolation rules, dependencies flow Hosts → Services → Repos/Clients → external libs.
  - The evidence gives the dependency direction, and the claim restates it as the flow of dependencies under the named rules.
- **PASS** Under Continuum Engine's Layer Isolation rules, layers must never be skipped.
  - The evidence's “No layer skipping” is a prohibition on bypassing the listed dependency direction.
- **PASS** Repo types, the records from Core/Repos/, never leak past the service layer.
  - The evidence directly states that repo types, defined as records from Core/Repos, never leak past the service layer.
- **PASS** In Continuum Engine, services consume repo types internally but return their own DTOs when the shape diverges.
  - The evidence directly states that services use repo types internally and outwardly return their own DTOs when shapes differ.
- **PASS** When repo and service shapes are identical early on, services may return repo types temporarily.
  - The evidence permits temporary service return of repo types when shapes are identical early on, and the claim states that permission without the host exception.
- **PASS** The host must never expose repo types, even when services return repo types temporarily because shapes are identical early on.
  - The evidence states that the host must never expose the temporarily returned repo types in the identical-shapes early-stage case.
- **PASS** Service types, the records from Core/Services/, are the domain model.
  - The evidence defines service types as records from Core/Services and identifies them as the domain model.
- **PASS** Hosts consume service types, the records from Core/Services/ that form the domain model.
  - The evidence says hosts consume the service types just defined, so the claim's subject and object are settled by the section.
- **PASS** Client types, the DTOs from Core/Clients/, are the API contract.
  - The evidence defines client types as DTOs from Core/Clients and identifies them as the API contract.
- **FAIL** Hosts reference client projects and return client DTOs from route handlers. — not atomic, wrong kind (should be Behaviour)
  - The evidence states both that hosts reference client projects and that route handlers return client DTOs, which are two separate architectural facts.
- **PASS** The host is the mapping layer, mapping service types to client DTOs.
  - The evidence directly states the host's mapping role from service types to client DTOs.
- **PASS** Hosts depend on Clients for shared request/response contracts.
  - The evidence directly states that hosts depend on Clients for shared request/response contracts.
- **FAIL** The API and its typed HTTP client use the exact same types. — not standalone
  - The evidence directly states that the API and its typed HTTP client use the exact same types.
- **PASS** In Continuum Engine, the host must contain no duplicate DTOs.
  - The evidence's “No duplicate DTOs in the host” states the same prohibition the claim asserts.
- **PASS** Enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums.
  - The evidence directly states where enums live and gives the typical Core/Repos location for domain enums.
- **PASS** Domain enums typically live in the Enums.cs file in Core/Repos/.
  - The evidence directly states that domain enums typically live in the Enums.cs file in Core/Repos.
- **PASS** Higher layers reference enums via project dependency.
  - The evidence directly states that higher layers reference enums through project dependency.
- **FAIL** Route handlers in Hosts/ map between layers. — wrong kind (should be Behaviour)
  - The evidence directly states that route handlers in Hosts/ perform the mapping between layers.
- **PASS** Services never reference client DTOs.
  - The evidence directly prohibits services from referencing client DTOs.
- **PASS** Clients never reference repo types.
  - The evidence directly prohibits clients from referencing repo types.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** Continuum Engine targets .NET 10 / C# 14.0.
  - The evidence states the target stack and forbids older frameworks, so the claim is a faithful design statement, though it omits the prohibition.
- **PASS** In Continuum Engine, code never targets older frameworks than .NET 10 / C# 14.0.
  - The evidence’s “Do not target older frameworks” directly supports the claim’s prohibition.
- **PASS** In Continuum Engine, only Dapper and Npgsql may be used for data access.
  - The evidence restricts the data-access stack to Dapper and Npgsql, and the claim adds the obvious scope of data access without changing the assertion.
- **PASS** In Continuum Engine, all SQL is parameterized, co-located, and never concatenated.
  - The evidence directly states that all SQL is parameterized, co-located, and never concatenated.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - The evidence requires schema and seed changes to edit the original init script in the named locations.
- **PASS** In Continuum Engine, an update script is never added for a schema or seed change.
  - The evidence explicitly says “Never add an update script” within the schema/seed-change rule.
- **FAIL** An existing database doesn't re-run an edited init script because DbUp journals scripts by name. — not standalone
  - The evidence explains the DbUp journaling behavior, but the claim uses an unqualified “existing database” and does not name the Continuum Engine context.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script, as described in `Continuum.AppHost/README.md`.
  - The evidence instructs rebuilding the dev database to apply an edited init script and points to the README.
- **FAIL** The Continuum Engine dev database's data is disposable, and is dropped after extraction tests anyway. — not atomic
  - The evidence states the data is disposable and is dropped after extraction tests, but the claim combines two separable assertions.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence directly requires the init scripts alone to build the current database.
- **FAIL** In Continuum Engine, existing update scripts get folded into the init scripts and deleted. — wrong kind (should be Rule)
  - The evidence says existing update scripts get folded in and deleted, which is a required outcome rather than neutral behaviour.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence directly states that Temporal workflows are deterministic.
- **PASS** In Continuum Engine, non-determinism occurs only inside Activities.
  - The evidence directly restricts non-determinism to Activities.
- **PASS** In Continuum Engine, a client never sees a Redis key.
  - The evidence directly says clients never see Redis keys.
- **PASS** In Continuum Engine, clients receive only Gateway URLs and attach tokens.
  - The evidence says clients see only Gateway URLs and attach tokens, which the claim faithfully rephrases as receiving.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence directly prohibits Gateways from calling inference providers.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence directly restricts inference execution to Workers.
- **PASS** In Continuum Engine, Span-based CommunityToolkit overloads are preferred.
  - The evidence directly says to prefer Span-based CommunityToolkit overloads.
- **PASS** In Continuum Engine, CommunityToolkit use is zero-copy, with no intermediate byte arrays.
  - The evidence states the zero-copy, no-intermediate-array requirement alongside the preference for Span-based overloads.
- **PASS** In Continuum Engine, new code that touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching must have a BenchmarkDotNet benchmark written for it.
  - The evidence requires writing a BenchmarkDotNet benchmark when new code touches hot or allocation-sensitive paths.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark comparing candidate approaches is written in `src/Core/Utilities/Continuum.Benchmarks`.
  - The evidence says the benchmark comparing candidate approaches is written in the named benchmarks directory.
- **PASS** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` move into `src/Core/Utilities/Continuum.Benchmarks` as they are touched.
  - The evidence says the older suites will move as they are touched, which is a future intent.
- **FAIL** In Continuum Engine, benchmarks use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically. — wrong kind (should be Rule)
  - The evidence is an instruction to use the named attributes, making this a rule rather than merely a design description.
- **PASS** In Continuum Engine, the benchmark is committed alongside the code so that the decision is reproducible.
  - The evidence requires committing the benchmark with the code so the decision is reproducible.
- **PASS** In Continuum Engine, gut feel is not evidence; numbers are.
  - The evidence directly states the principle that gut feel is not evidence and numbers are.
- **PASS** A parameter is never fitted on a metric that a weaker setting improves for free, because recall rises monotonically as a retrieval threshold falls, so fitting on recall alone drives the threshold until the gate stops firing.
  - The evidence gives the rule and its recall-threshold reason in the same sentence.
- **PASS** Fitting on recall alone drives the retrieval threshold until the gate stops firing, and the headline number improves while the mechanism beneath it dies.
  - The evidence directly describes the behavioural consequence of fitting on recall alone.
- **PASS** In Continuum Engine, a parameter is fitted on a balanced objective of recall and correct abstention.
  - The evidence requires fitting on the balanced objective of recall and correct abstention.
- **PASS** Where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence requires applying mechanism invariants as an admissibility filter over the parameter grid.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records the dated decision to reject the top-scoring configuration for a specific reachability failure.
- **FAIL** The configuration rejected on 2026-09-21 would have been judged wrong as a judgement call. — wrong kind (should be Decision)
  - The evidence says the rejected configuration would have been judged wrong under a judgement call, which is part of the decision record rather than today’s status.
- **PASS** In Continuum Engine, the primary source must be read and not summarised.
  - The evidence directly commands reading the primary source and not summarising it.
- **PASS** A search summary is not a citation.
  - The evidence directly states that a search summary is not a citation.
- **PASS** On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed.
  - The evidence records the dated status that four primary sources were worked from summaries for a stated reason.
- **PASS** After `pdftotext -layout` was installed, the re-read of the four primary sources overturned five claims, three of which were about this codebase's own activation spec.
  - The evidence records that the later re-read overturned five claims, three about the codebase’s activation spec.
- **FAIL** In Continuum Engine, `pdftotext` is available and must be used to read papers. — not atomic, wrong kind (should be Rule)
  - The evidence combines the availability of `pdftotext` with a rule to use it, so the claim is not atomic.
- **PASS** In Continuum Engine, a paper that is not already in `docs/research/` is fetched with `curl -sk`.
  - The evidence says to `curl -sk` the paper if it is not already in `docs/research/`.
- **PASS** When a source genuinely cannot be read, the claim is marked as secondary and the reason is said, so the recheck list already exists when access arrives.
  - The evidence gives the rule for unreadable sources and its reason for maintaining the recheck list.
- **PASS** An example model's settings are never quoted as an architecture default.
  - The evidence directly prohibits quoting an example model’s settings as architecture defaults.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`.
  - The evidence defines the ACT-R tutorial model settings.
- **FAIL** The architecture defaults are `0.0`, `nil` and `1.0`. — not standalone
  - The evidence states the architecture defaults, but the claim leaves “the architecture” unspecified outside the section.
- **FAIL** Multiple secondary sources repeat the tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — not standalone
  - The evidence describes the propagation behaviour, but “the tutorial numbers” requires the preceding ACT-R context to identify its subject.
- **PASS** Defaults come from the reference manual or the source, never from a worked example.
  - The evidence directly states where defaults may and may not come from.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence directly prohibits evaluation-corpus documents that describe the evaluation.
- **PASS** Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the inflation is invisible.
  - The evidence describes how contaminating documents score as gold and hides the inflation.
- **PASS** A results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - The evidence records the specific past inflation event caused by a results table.
- **FAIL** Hand-maintained exclusion lists do not work, because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - The evidence explains why hand-maintained exclusion lists fail, which is a behavioural/design observation rather than a decision.
- **FAIL** The rule is enforced in code: the run fails if any corpus section mentions an arm or probe identifier. — unsupported, unfaithful, not standalone, wrong kind (should be Rule)
  - The evidence commands the code to fail the run, not that the rule is currently enforced, and “the rule” is not identified in the claim.

**Missed**
- The ACT-R architecture defaults corresponding to `:rt`, `:ans`, and `:lf` are `0.0`, `nil`, and `1.0`, respectively.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **FAIL** In Continuum Engine's build infrastructure, `Directory.Build.props` centralizes TFM, nullable, implicit usings and `<Version>`. — wrong kind (should be Behaviour)
  - The evidence states that Directory.Build.props centralizes TFM, nullable, implicit usings, and Version, which is exactly what the claim asserts.
- **PASS** In Continuum Engine, csproj files must not duplicate the TFM, nullable, implicit usings and `<Version>` settings centralized in `Directory.Build.props`.
  - The surrounding bullet ties 'Do not duplicate in csproj files' to the centralized Directory.Build.props settings, so the claim is supported by the section.
- **FAIL** In the Continuum Engine build, analyzers are errors, so the build has zero warnings. — unfaithful, not atomic
  - The evidence says analyzers are errors and that the build has zero warnings, but the causal link is to the listed analyzer settings, not to 'analyzers are errors' alone.
- **FAIL** The Continuum Engine build sets `AnalysisLevel latest-recommended`, `EnforceCodeStyleInBuild` and `TreatWarningsAsErrors`, so the build has zero warnings. — not atomic
  - The evidence directly states the three settings and the consequence that the build has zero warnings, which the claim asserts.
- **FAIL** In Continuum Engine, code fixes what an analyzer rule flags. — unsupported, unfaithful
  - The evidence is an imperative to fix what a rule flags, not a statement that code fixes what an analyzer rule flags.
- **PASS** In Continuum Engine, where a rule is wrong for one site, the rule is suppressed at that site with a justification, using `[SuppressMessage(..., Justification = ...)]` or a scoped `#pragma`.
  - The evidence states the condition, site-local suppression, justification requirement, and the two allowed suppression mechanisms.
- **PASS** In Continuum Engine, only a rule wrong for the whole repo goes in `.editorconfig`, and it goes there with a comment.
  - The evidence states that only whole-repo rule problems go in .editorconfig and that this is done with a comment.
- **PASS** In Continuum Engine, tests pass `TestContext.Current.CancellationToken` (xUnit1051).
  - The evidence directly says tests pass TestContext.Current.CancellationToken and identifies the rule as xUnit1051.
- **FAIL** In Continuum Engine, `Directory.Packages.props` provides central package management. — wrong kind (should be Behaviour)
  - The evidence describes Directory.Packages.props as central package management, which the claim expresses as providing central package management.
- **PASS** In Continuum Engine, all NuGet package versions live in `Directory.Packages.props`.
  - The evidence says all NuGet versions live in Directory.Packages.props, which the claim restates as all NuGet package versions living there.
- **PASS** In Continuum Engine, `Test.Build.props` is auto-imported for `*.Test`, `*.Tests` and `*.Testing` projects.
  - The evidence directly states that Test.Build.props is auto-imported for the named project name patterns.
- **FAIL** In Continuum Engine, `Test.Build.props` provides `xunit.v3`, NSubstitute, coverlet, `OutputType=Exe`, and `global using Xunit`. — wrong kind (should be Behaviour)
  - The evidence lists exactly the packages and settings that Test.Build.props provides.
- **PASS** In Continuum Engine, a test csproj must not manually add the packages and settings that `Test.Build.props` provides.
  - The surrounding bullet ties 'Do not add these to a test csproj manually' to the packages and settings provided by Test.Build.props.
- **PASS** Continuum Engine test projects use neither `Microsoft.NET.Test.Sdk` nor a VS runner because xunit.v3 test projects are self-executing.
  - The evidence states there is no Microsoft.NET.Test.Sdk and no VS runner, and gives the self-executing xunit.v3 nature as the reason.
- **FAIL** In Continuum Engine, xunit.v3 test projects are self-executing. — wrong kind (should be Behaviour)
  - The evidence directly states that xunit.v3 test projects are self-executing.
- **FAIL** In Continuum Engine, `global.json` pins the .NET SDK band. — wrong kind (should be Behaviour)
  - The evidence directly states that global.json pins the .NET SDK band.
- **PASS** In Continuum Engine, documentation must not quote a specific SDK or package version.
  - The evidence directly forbids quoting a specific SDK or package version in documentation.
- **PASS** In Continuum Engine, the live SDK and package version values are read from `global.json` and `Directory.Packages.props`.
  - The evidence says to read global.json and Directory.Packages.props for the live values, which the claim restates.
- **FAIL** In Continuum Engine, code prefers the latest stable release of every package. — unsupported, unfaithful
  - The evidence is an imperative to prefer the latest stable release of every package, not a statement that code prefers it.
- **PASS** Continuum Engine prefers the latest stable release of every package because the project tracks cutting edge deliberately.
  - The evidence states the preference and gives the project's deliberate tracking of cutting edge as the reason.
- **PASS** In Continuum Engine, package versions are bumped in `Directory.Packages.props` only, never per-project.
  - The evidence directly states that package bumps happen only in Directory.Packages.props and never per-project.
- **FAIL** In Continuum Engine, `.editorconfig` enforces indent style, braces (`true:error`), file-scoped namespaces, `var` preference and using placement. — wrong kind (should be Behaviour)
  - The evidence lists the style rules enforced by .editorconfig, including the specific braces setting.
- **FAIL** In Continuum Engine, `nuget.config` holds NuGet feed configuration. — wrong kind (should be Behaviour)
  - The evidence describes nuget.config as the NuGet feed configuration, which the claim restates as holding that configuration.
- **PASS** In Continuum Engine, versioning is pure semver only, such as `0.1.0`.
  - The evidence states that versioning is pure semver only and gives 0.1.0 as the example.
- **PASS** In Continuum Engine, versions never carry `-dev`, `-rc` or `-beta` suffixes.
  - The evidence says versions have no -dev, -rc, or -beta suffixes, which the claim states as never carrying those suffixes.
- **PASS** In Continuum Engine, `scripts/` contains `sync-refs.ps1` and `sync-refs.sh`.
  - The evidence identifies sync-refs.ps1 and sync-refs.sh as the contents of scripts/.
- **PASS** In Continuum Engine, `sync-refs.ps1` and `sync-refs.sh` synchronize upstream reference repos into `_ref/`.
  - The evidence states that the two sync-refs scripts synchronize upstream reference repos into _ref/.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** In client-side relay consumption, the lifecycle has three phases: Connect, then Run, then Dispose.
  - The evidence explicitly states the three-phase lifecycle as Connect, Run, Dispose, which is what the claim asserts.
- **PASS** In client-side relay consumption, `Channel<T>` bridges transport callbacks into async processing.
  - The evidence says Channel<T> bridges transport callbacks into async processing, exactly the behavior claimed.
- **PASS** In client-side relay consumption, completion is determined by counting terminal events.
  - The evidence instructs counting terminal events to determine completion, supporting the claim's positive completion rule.
- **PASS** In client-side relay consumption, completion must never be determined by waiting for the channel or transport to close.
  - The evidence's 'don't wait for channel/transport close' supports the claim's prohibition against determining completion by waiting.
- **PASS** In client-side relay consumption, the transport connection owner implements `IAsyncDisposable`.
  - The evidence states that the transport connection owner implements IAsyncDisposable, matching the claim.
- **PASS** In client-side relay consumption, the transport connection owner stores the connection and the subscription as fields.
  - The evidence directs storing the connection and subscription as fields, exactly what the claim asserts.
- **PASS** In client-side relay consumption, send and receive are fully decoupled via `Task.WhenAll`.
  - The evidence says send and receive are fully decoupled via Task.WhenAll, which is the design relationship claimed.
- **PASS** In client-side relay consumption, send does not block receive, and receive does not block send.
  - The evidence's 'Neither blocks the other' refers to send and receive and supports the claim's mutual non-blocking behavior.
- **PASS** The reference implementation for client-side relay consumption is `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`.
  - The evidence names the given file as the reference for this client-side relay consumption topic, which supports reading it as the reference implementation.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **FAIL** In Continuum Engine, when something isn't working end-to-end you decompose first and never guess, instead of keeping the full system restarted in hope of different output. — not standalone
  - The evidence gives the decompose-first rule and its prohibition on restarting the full system, and the claim restates it, but uses the pronoun 'you'.
- **FAIL** In Continuum Engine, the developer writes the smallest possible integration test that isolates the suspect layer. — not standalone
  - The evidence gives a directive to write the smallest isolation test during end-to-end failure, and the claim states that directive, but omits the triggering condition.
- **FAIL** In Continuum Engine, the test that finds the bug in 2 seconds is always better than the 47th AppHost restart. — not standalone
  - The evidence exactly states that the 2-second bug-finding test is always better than the 47th AppHost restart, and the claim repeats that comparison, but 'the test' is not named fully outside the preceding sentence.
- **FAIL** In Continuum Engine, the developer uses the integration test harness that already exists rather than building another. — unsupported, unfaithful
  - The evidence says to use the existing `Continuum.Integration.Tests` harness, but the claim adds the unstated alternative 'rather than building another'.
- **PASS** `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure.
  - The evidence states exactly that `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure, and the claim asserts the same design fact.
- **PASS** In Continuum Engine, the developer writes a focused test against the specific layer that's failing.
  - The evidence directs writing a focused test against the specific failing layer, and the claim names the developer and that same target.
- **PASS** In Continuum Engine, the developer runs the focused integration test written against the failing layer.
  - The evidence's 'Run it' resolves in the section to the focused integration test just written, and the claim states that action without a pronoun.
- **PASS** In Continuum Engine, the developer reads the assertion failure produced by the focused integration test.
  - The evidence directs reading the assertion failure from the focused test, and the claim names the developer and the produced failure.
- **PASS** In Continuum Engine, the developer fixes the code after reading the assertion failure.
  - The evidence's sequence 'Read the assertion failure. Fix the code.' supports fixing after reading, and the claim restates that order.
- **PASS** In Continuum Engine, a workflow that isn't processing is debugged by stripping the stack: the developer must not debug through Console → API → Temporal → Worker.
  - The evidence says not to debug through the full Console-API-Temporal-Worker chain when a workflow is not processing, and the claim restates that prohibition.
- **FAIL** In Continuum Engine, the developer connects a `TemporalClient` directly, starts a workflow, signals it and queries it. — not standalone, wrong kind (should be Rule)
  - The evidence gives the direct `TemporalClient` debugging sequence, and the claim restates it, but contains the pronoun 'it' and is an imperative rule rather than behaviour.
- **PASS** In Continuum Engine, if the workflow works when driven directly by a `TemporalClient`, the problem is upstream of the workflow.
  - The evidence says that if the direct workflow test works, the problem is upstream, and the claim makes that diagnostic consequence explicit.
- **PASS** In Continuum Engine, if the workflow fails when driven directly by a `TemporalClient`, the problem is in the workflow itself.
  - The evidence says that if the direct workflow test does not work, the problem is in the workflow, and the claim makes that diagnostic consequence explicit.
- **PASS** In Continuum Engine, debugging strips the stack by binary search rather than by full-stack prayer.
  - The evidence chooses binary search over full-stack prayer, and the claim states that same debugging-method choice.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** The Continuum Engine's Coding Rules reference points to docs/STRUCTURE.md for the project layout.
  - The evidence gives a labeled link for Project layout, and the section context places it in the Continuum Engine Coding Rules reference, so the claim soundly identifies the pointer.
- **PASS** In Continuum Engine, the reference repos are listed in docs/REFS.md.
  - The evidence gives a labeled link for Reference repos, and the section identifies it as Continuum Engine, so the claim adds no unsupported content.
- **PASS** In Continuum Engine, local models are documented in docs/models/LOCAL_LLM.md.
  - The evidence gives a labeled link for Local models, and the section identifies it as Continuum Engine, so the claim faithfully states the documentation location.
- **PASS** In Continuum Engine, the architecture is documented in docs/arch/MILESTONE_00.md.
  - The evidence gives a labeled link for Architecture, and the section identifies it as Continuum Engine, so the claim faithfully states the documentation location.

