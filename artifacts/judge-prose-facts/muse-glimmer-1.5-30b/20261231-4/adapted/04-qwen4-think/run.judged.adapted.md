# Judgement — 1

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** In the Laws of the Context Store, precedence between Law Zero and the four laws must be handled precisely, because it is the part Asimov got wrong. — unfaithful
  - The evidence gives the Asimov error and a call for precision, while the claim restates that call as a must, which is stronger than worth being precise.
- **PASS** Asimov's Zeroth Law said to protect humanity above protecting any individual.
  - The evidence defines Asimov's Zeroth Law as protecting humanity above any individual, and the claim states exactly that definition without addition.
- **FAIL** Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good. — not atomic
  - The evidence states both that Asimov's Zeroth Law was added as an upgrade and that it licensed harming people, but the claim joins those two distinct assertions into one fact.
- **PASS** In the Laws of the Context Store, a spirit that can override rules is not a spirit.
  - The evidence states that a spirit that can override rules is not a spirit, and the claim restates that classification without addition.
- **PASS** In the Laws of the Context Store, a spirit that can override rules is a rule with unbounded scope.
  - The evidence's It refers to a spirit that can override rules and calls it a rule with unbounded scope, and the claim makes that subject explicit without adding the separate consequence.
- **PASS** In the Laws of the Context Store, a spirit that can override rules will be used to justify anything.
  - The evidence's It refers to a spirit that can override rules and says it will be used to justify anything, and the claim makes that subject explicit.
- **PASS** In the Laws of the Context Store, the four laws are binding.
  - The evidence states the four laws are binding, and the claim restates that normativity without addition.
- **PASS** Law Zero never authorises breaking one of the four laws.
  - The evidence states Law Zero never authorises breaking one, with one referring to one of the four laws in context, and the claim preserves the never qualifier.
- **PASS** Law Zero governs the space that the four laws do not reach.
  - The evidence states Law Zero governs the space the laws do not reach, and the claim restates that scope with the four laws made explicit.
- **PASS** If Law Zero's spirit ever seems to require violating one of the four laws, that is a signal the law is wrong and should be amended deliberately, in the open.
  - The evidence states that an apparent need to violate a law signals the law is wrong and should be amended deliberately in the open, and the claim preserves that condition and prescription.
- **PASS** In the Laws of the Context Store, a law that Law Zero's spirit seems to require violating must never be circumvented in the name of a higher good.
  - The evidence adds never circumvented in the name of a higher good to that conditional, and the claim states that prohibition for the relevant law without strengthening it.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** Under the Context Store's Second Law — Reachability, no claim may be made permanently unretrievable, except where the First Law's cascade removes the claim entirely at a user's request.
  - The evidence states the prohibition and its First Law exception verbatim and the claim restates both without addition.
- **PASS** Under the Context Store's Second Law — Reachability, the sole exception is where the First Law's cascade removes the claim entirely at a user's request.
  - The evidence's except clause identifies the First Law cascade at a user's request as the exception and the claim restates that exception as sole without adding another fact.
- **PASS** Under the Context Store's Second Law — Reachability, preservation without reachability is a sealed vault: the claim is kept but cannot be reached.
  - The evidence calls preservation without reachability a sealed vault and the claim restates the metaphor while unpacking preservation and lack of reachability from those same words.
- **PASS** Under the Context Store's Second Law — Reachability, a claim that cannot be retrieved has been deleted in every sense that matters.
  - The evidence states that an unretrievable claim has been deleted in every sense that matters and the claim restates that equivalence directly.
- **FAIL** Under the Context Store's Second Law — Reachability, preservation is not enough, because a claim that cannot be retrieved has been deleted in every sense that matters. — unsupported, unfaithful, wrong kind (should be Definition)
  - The evidence only states that an unretrievable claim has been deleted in every sense that matters, while the claim adds that preservation is not enough and frames the statement as a rule.
- **PASS** Under the Context Store's Second Law — Reachability, a `β` floor inside the base-level log `B_i` keeps activation asymptoting, never letting it run to −∞.
  - The evidence gives a beta floor inside the base-level log with asymptotic activation and lists B_i as its location, and the claim restates that mechanism and location.
- **PASS** Under the Context Store's Second Law — Reachability, the `β` floor that keeps activation asymptoting lives inside the base-level log `B_i`.
  - The evidence gives the same beta floor location and asymptotic effect, and the claim restates the location and effect while omitting the lower bound.
- **PASS** Under the Context Store's Second Law — Reachability, the ceiling at `ceiling(i)` is `min(raw, ceiling)`.
  - The evidence defines the ceiling as min(raw, ceiling) and lists ceiling(i) as its location, and the claim restates that formula and location.
- **FAIL** Under the Context Store's Second Law — Reachability, the ceiling `min(raw, ceiling)` caps how high a claim goes and never pushes it below τ. — wrong kind (should be Design)
  - The evidence describes the ceiling's upper cap and lower tau bound as mechanism properties rather than a must or must-not rule, and the claim restates those properties.
- **PASS** Under the Context Store's Second Law — Reachability, the ceiling that caps a claim's rise and never pushes it below τ is enforced at `ceiling(i)`.
  - The evidence gives the ceiling bound properties and lists ceiling(i) as its location, and the claim restates the bounds and enforcement location.
- **PASS** Under the Context Store's Second Law — Reachability, candidate generation is unthresholded and union-based so that a dormant claim still reaches scoring.
  - The evidence states that candidate generation is unthresholded and union-based so a dormant claim still reaches scoring, and the claim restates that design.
- **PASS** Under the Context Store's Second Law — Reachability, the unthresholded, union-based candidate generation is described in RECALL_AND_ACTIVATION §3.
  - The evidence gives the candidate generation attributes and lists RECALL_AND_ACTIVATION section 3 as its location, and the claim restates the attributes and source.
- **PASS** Under the Context Store's Second Law — Reachability, an unthresholded deliberate-search path exists alongside gated recall.
  - The evidence states that an unthresholded deliberate-search path exists alongside gated recall, and the claim restates that existence and relation.
- **PASS** Under the Context Store's Second Law — Reachability, the unthresholded deliberate-search path that exists alongside gated recall is `SearchCorpusAsync`.
  - The evidence states the deliberate-search path existence and lists SearchCorpusAsync as its location, and the claim identifies that implementation.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability

- **PASS** Under the Context Store's Third Law — Contestability, any claim may be contradicted by any author.
  - The evidence states verbatim that any claim may be contradicted by any author, and the claim asserts exactly that under the Third Law without adding conditions.
- **PASS** Under the Context Store's Third Law — Contestability, contradiction is always surfaced and never silently resolved.
  - The evidence states contradiction is always surfaced and never silently resolved, and the claim repeats both parts without strengthening or weakening them.
- **PASS** Under the Context Store's Third Law — Contestability, a correction competes on at least equal footing with what it corrects.
  - The evidence states a correction competes on at least equal footing with what it corrects, and the claim asserts exactly that without addition.
- **PASS** Under the Context Store's Third Law — Contestability, weakness is surfaced on the same terms as contradiction.
  - The evidence states weakness is surfaced on the same terms as contradiction and elaborates its types, and the claim asserts only the surfacing equivalence without adding content.
- **PASS** Under the Context Store's Third Law — Contestability, a claim that is thin, ungrounded, unexamined or of unknown currency must be presented as such.
  - The evidence requires thin, ungrounded, unexamined or unknown-currency claims to be presented as such, and the claim asserts exactly that requirement.
- **PASS** Reachability without contestability means the dominant view can be found but never displaced.
  - The evidence defines reachability without contestability by the ability to find but not displace the dominant view, and the claim paraphrases that definition without altering its meaning.
- **PASS** Under the Context Store's Third Law — Contestability, contradiction is enforced by `CONTRADICTS` edges, with retrieval returning both sides flagged `Contested`, at R4.
  - The evidence lists CONTRADICTS edges and retrieval returning both sides flagged Contested under R4, and the claim reports both enforcement elements and location accurately.
- **PASS** Under the Context Store's Third Law — Contestability, `EntryKind.Correction` inherits at minimum the band of what it corrects, enforced at `ceiling(i)`.
  - The evidence lists EntryKind.Correction inheriting at minimum the corrected band at ceiling(i), and the claim reports that inheritance and location without addition.
- **PASS** Under the Context Store's Third Law — Contestability, supersession requires a superseding entry that is itself scored by the same rules, enforced at R5.
  - The evidence requires a superseding entry itself scored by the same rules at R5, and the claim asserts exactly that requirement and location.
- **PASS** Under the Context Store's Third Law — Contestability, corroboration requires independent authors, enforced at R3.
  - The evidence requires independent authors for corroboration at R3 with an added reason, and the claim asserts only the requirement and location, which is a permissible subset.
- **PASS** Corroboration requires independent authors under the Context Store's Third Law — Contestability so that contestation cannot be drowned by volume.
  - The evidence requires independent authors for corroboration so contestation cannot be drowned by volume at R3, and the claim asserts both the requirement and its reason under the Third Law.
- **PASS** Under the Context Store's Third Law — Contestability, concreteness deficits are computed and returned with every result, enforced at R7.
  - The evidence lists concreteness deficits computed and returned with every result at R7, and the claim reports that computation, return, and location without addition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the Context Store, not everything is equally replaceable.
  - The evidence states that not everything in the store is equally replaceable, and the claim asserts only that same fact for the Context Store.
- **PASS** The Four Laws treat everything in the Context Store as if it were equally replaceable.
  - The evidence says the Four Laws treat the store as if it were equally replaceable, and the claim restates that treatment without adding a condition or reason.
- **PASS** In the Context Store, content is divided into three tiers according to what survives a rebuild.
  - The evidence introduces three tiers by what survives a rebuild, and the claim asserts the same three-tier division and criterion.
- **PASS** In the Context Store's tiers, Derived content is entries and corpus chunked from an ingested document.
  - The table defines Derived by entries and corpus chunked from an ingested document, and the claim gives exactly that definition.
- **PASS** Derived content in the Context Store is reproducible: re-ingesting the ingested document reproduces it.
  - The table marks Derived as reproducible by re-ingesting the document, and the claim states that same reproducibility and method.
- **PASS** In the Context Store's tiers, Witnessed content is a claim extracted from a conversation or a directly typed assertion.
  - The table defines Witnessed by a claim extracted from a conversation or a directly typed assertion, and the claim gives exactly that definition.
- **FAIL** Witnessed content in the Context Store is not reproducible, because the moment happened once. — wrong kind (should be Design)
  - The table marks Witnessed as not reproducible because the moment happened once, and the claim states that same non-reproducibility with its reason.
- **PASS** In the Context Store's tiers, Adjudicated content consists of judgements such as *this supersedes that*, *these two are the same*, *this source is unreliable*, and *this claim is wrong*.
  - The table lists the four Adjudicated judgement examples, and the claim reproduces them as examples of Adjudicated content.
- **FAIL** Adjudicated content in the Context Store is never reproducible, because it is human judgement. — wrong kind (should be Design)
  - The table marks Adjudicated as never reproducible because it is human judgement, and the claim states that same fact with its reason.
- **PASS** Derived content in the Context Store is cheap.
  - The evidence states directly that Derived content is cheap, and the claim asserts only that same property.
- **PASS** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence says Derived content is purged and rebuilt for the three stated triggers, and the claim lists the same behaviour and triggers.
- **PASS** Derived content in the Context Store can be purged and rebuilt freely.
  - The evidence says purging and rebuilding Derived content should be freely possible, and the claim expresses that same free purge-and-rebuild permission as a rule.
- **FAIL** Adjudications in the Context Store are the opposite of Derived content: they are not cheap and not rebuildable. — unsupported, unfaithful, not atomic, wrong kind (should be Status)
  - The quoted evidence says only that adjudications are the opposite, without stating that they are not cheap and not rebuildable, and the claim adds those two distinct properties.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence describes adjudications as the accumulated output of the neuromancer doing the one job nothing else can do, and the claim gives that same description.
- **FAIL** Nothing regenerates adjudications in the Context Store. — wrong kind (should be Status)
  - The evidence states factually that nothing regenerates adjudications, which is a present absence rather than a must-never prescription, and the claim preserves that fact.
- **FAIL** Storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence states that co-locating adjudications risks destroying the only irreplaceable thing on every purge, and the claim states that same risk without itself stating a prohibition.
- **PASS** Adjudications live apart from regenerable content, in `context_adjudications`, outside the purge path.
  - The evidence places adjudications apart in context_adjudications outside the purge path, and the claim states that same separate placement.
- **PASS** The `context_adjudications` table is append-only.
  - The evidence specifies context_adjudications as append-only, and the claim states that same only-append constraint on the named table.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild of the Context Store mints new `entry_id` values, so any judgement referencing an old `entry_id` dangles.
  - The evidence states a purge-and-rebuild mints new entry_id values so a referencing judgement dangles, and the claim restates that causal behaviour for the Context Store without adding or strengthening anything.
- **PASS** In the Context Store's adjudication record, adjudications anchor on content hash plus source path plus section path, not on `entry_id`.
  - The section heading and evidence state adjudications anchor on content hash plus source path plus section path rather than entry_id, and the claim states that anchoring design directly.
- **PASS** Adjudications anchor on content hash plus source path plus section path because that identity is one a rebuild reproduces when the underlying material is unchanged.
  - The evidence links the anchoring choice to an identity a rebuild reproduces when material is unchanged, and the claim presents that reproducibility as the anchoring purpose without adding a further reason.
- **PASS** In the Context Store's adjudication record, when the material has changed the adjudication's anchor fails to resolve, loudly.
  - The evidence states that when material has changed the anchor fails to resolve loudly, and the claim repeats that behaviour with the adjudication-record qualifier.
- **PASS** In the Context Store's adjudication record, an anchor that fails to resolve loudly because the material has changed is treated as correct rather than unfortunate.
  - The evidence calls the loud failure correct rather than unfortunate, and the claim identifies that evaluative choice for a changed-material anchor without adding an alternative implementation.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence states a neuromancer's judgement does not automatically transfer to a rewrite because the rewrite may fix the adjudicated issue or introduce a new one, and the claim preserves both the rule and its reasons.
- **PASS** In the Context Store's adjudication record, a dangling adjudication becomes a queue item reading "this judgement has lost its target, re-examine it", which is the honest outcome.
  - The evidence states a dangling adjudication becomes the quoted re-examine queue item and calls that the honest outcome, and the claim repeats that behaviour and characterisation.
- **PASS** In the Context Store's adjudication record, a dangling adjudication is never silently re-applied, because silently re-applying it would be fabrication.
  - The evidence states silently re-applying a dangling adjudication would be fabrication, and the claim expresses that prohibition with the stated fabrication reason.
- **PASS** In the Context Store's adjudication record, a dangling adjudication is never silently dropped, because silently dropping it would be loss.
  - The evidence states silently dropping a dangling adjudication would be loss, and the claim expresses that prohibition with the stated loss reason.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **PASS** Tier 1 enforcement, making a violation structurally impossible, is cheaper and stronger than any check.
  - The Tier 1 heading and the opening line support that this structural approach is cheaper and stronger than any check, and the claim faithfully restates it.
- **PASS** The examples of Tier 1 enforcement follow directly from the laws.
  - The introductory line in the Tier 1 section says the examples follow directly from the laws, and the claim preserves that attribution without addition.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The evidence directly states that IContextRepo exposes no delete outside the GDPR cascade, and the claim restates it faithfully.
- **FAIL** The First Law cannot be violated through the repository because IContextRepo has no method that deletes. — wrong kind (should be Design)
  - The evidence gives a structural impossibility arising from the absence of a deleting method, so the claim is a design property rather than a prescriptive rule and it faithfully preserves the reason.
- **PASS** Recall returns a RecallResult, never a bare IReadOnlyList<ContextEntry>.
  - The evidence directly states Recall's return type and the excluded bare list type, and the claim restates both faithfully.
- **FAIL** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about. — wrong kind (should be Design)
  - The evidence states that entries cannot be obtained without the budget and deficit disclosure because it is attached to the returned result, making this a design property rather than a rule and the claim preserves the reason.
- **FAIL** The disclosure comes attached to the thing it discloses about. — not standalone, wrong kind (should be Design)
  - The quoted phrase is present, but the claim lifts it without naming RecallResult, OmittedForBudget, or the deficit flags, so it is a context-dependent design explanation rather than a standalone definition.
- **PASS** Scoring returns an ActivationTrace, never a bare double.
  - The evidence directly states Scoring's return type and the excluded bare double, and the claim restates both faithfully.
- **FAIL** An unexplainable ranking is not representable. — wrong kind (should be Design)
  - The evidence directly states that an unexplainable ranking is not representable, a structural design consequence rather than a present-day status claim.
- **PASS** ContextLineage is init-only.
  - The evidence directly states that ContextLineage is init-only, and the claim restates that design property faithfully.
- **FAIL** Append-only is a property of the ContextLineage type, not a convention. — wrong kind (should be Design)
  - The evidence states append-only is a property of the type rather than a convention, and the claim faithfully names ContextLineage while describing a design property rather than a rule.

**Missed**
- Enforcement consists of four tiers, ordered strongest first.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Suppressions are claims

- **FAIL** Under the Context Store's laws, a linter that cannot be suppressed gets disabled wholesale, which is worse than not having the linter at all. — wrong kind (should be Behaviour)
  - The evidence states that an unsuppressible linter gets disabled wholesale and that is worse than not having it, and the claim restates that consequence without adding a prescription.
- **FAIL** Under the Context Store's laws, a linter that can be suppressed only with a written justification turns every suppression into an artifact. — wrong kind (should be Behaviour)
  - The evidence says a linter suppressible only with a written justification turns every suppression into an artifact, and the claim restates that effect, but the effect is behaviour rather than a design part or technology.
- **PASS** In the Context Store's laws, a suppression is allowed only with a written justification.
  - The evidence limits suppression to cases with a written justification, and the claim restates that limitation as a may-only rule.
- **PASS** The pragma comment carrying a justification is a claim about why a Context Store law was set aside.
  - The evidence calls the comment a claim about why a law was set aside, and the claim restates only that definitional part for the pragma comment.
- **FAIL** A suppression's justification comment is attributed by `git blame`, preserved in history, and contestable in review. — not atomic, wrong kind (should be Behaviour)
  - The evidence attributes the comment to git blame and says it is preserved and contestable, but the claim bundles those three independent properties into one assertion.
- **PASS** Under the Context Store's laws, suppressions are subject to the same treatment as everything else in the store.
  - The evidence states that suppressions are subject to the same treatment as everything else in the store, and the claim restates that governing treatment statement.
- **PASS** The recurring move in the Context Store's enforcement is to not try to prevent the thing but to make the thing leave a mark.
  - The evidence identifies the recurring move as not preventing the thing but making it leave a mark, and the claim restates that choice between prevention and marking.
- **PASS** Today none of the suppression-as-claim mechanism under the Context Store's laws is built.
  - The evidence states in the present that none of this is built, and the claim restates that current unbuilt status for the suppression-as-claim mechanism.
- **PASS** The unbuilt suppression mechanism under the Context Store's laws is all ordinary Roslyn work.
  - The evidence states that all of it is ordinary Roslyn work, and the claim restates that implementation basis for the unbuilt mechanism.
- **PASS** Making suppressions leave a mark is described as the most direct way to stop the Context Store's laws from being a document nobody reads.
  - The evidence says it is the most direct way to stop the laws from being a document nobody reads, and the claim restates that purpose for making suppressions leave a mark.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **FAIL** The Context Store's threat model is explicit about which parties are currently hard to tamper with because the answer is changing. — unsupported, unfaithful, wrong kind (should be Purpose)
  - The evidence says only that it is worth being explicit about tamper-resistant parties, not that the threat model is explicit, so the claim asserts a status the quote does not give.
- **PASS** Today, in the Context Store, the reasoner is a partial check.
  - The evidence directly states that today the reasoner is a partial check, and the claim adds only the section's Context Store context.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence directly states that a hosted frontier model is a party the operator cannot silently modify.
- **PASS** If the Context Store is captured but the model is not, the model can notice — decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence directly gives the captured-store, uncaptured-model condition and the two ways the model can notice.
- **FAIL** A model that is not captured provides a genuine, if accidental, separation of powers over the captured Context Store. — wrong kind (should be Behaviour)
  - Reading the preceding sentence settles that 'that' refers to an uncaptured model facing a captured store, and the claim keeps the genuine, if accidental, qualifier.
- **PASS** In the Context Store, the reasoner's status as a partial check is temporary.
  - In context, 'it' is the reasoner's partial-check status, and the claim correctly states that this status is temporary.
- **PASS** Local models are already viable as the reasoner for the Context Store and will only get easier to run well.
  - The evidence states local models are already viable here and will only get easier to run well, with 'here' resolved by the section to the reasoner role.
- **PASS** LM Studio is the default provider for the Context Store's model.
  - The evidence parenthetically identifies LM Studio as the default provider, and the claim places that provider in the section's model context.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence directly lists fine-tuning, system-prompting, or weight-editing a locally-run model to confabulate on command.
- **PASS** Once a locally-run model can be edited to confabulate, the operator controls both the record and the reasoner and the separation of powers is gone.
  - The evidence directly states that at that point the operator controls both the record and the reasoner and the separation is gone.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The evidence directly states the prohibition that no safeguard may depend on model behaviour.
- **FAIL** In the Context Store, enforcement that leans on "the LLM will notice" evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence states the evaporation consequence, but that consequence is an effect of leaning on the model rather than itself a must or prohibition.
- **FAIL** The fact that enforcement leaning on the model evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer. — wrong kind (should be Design)
  - The evidence calls the evaporation fact the strongest argument for keeping the Four Laws mechanical and in the data layer, which describes how the laws are built rather than prescribing a rule itself.
- **FAIL** Law Zero is meant to be a correspondence property rather than a judgement the model is asked to make. — wrong kind (should be Design)
  - The evidence presents Law Zero as a correspondence property rather than a model judgement, describing how Law Zero is to be built rather than imposing a prohibition.
- **PASS** The durable defence in the Context Store is tamper-evidence, not incorruptibility.
  - The evidence explicitly contrasts tamper-evidence with incorruptibility as the durable defence, a choice between alternatives.
- **PASS** Two tamper-evidence mechanisms are named for the Context Store and neither is built.
  - The evidence introduces two mechanisms and states neither is built, so the claim's count and unbuilt status are supported in context.
- **PASS** The first tamper-evidence mechanism named for the Context Store is hash-chained lineage.
  - In context the first bullet under the two mechanisms is hash-chained lineage, so the claim correctly identifies the first mechanism.
- **PASS** In hash-chained lineage, each `context_lineage` row carries a hash of its predecessor.
  - The evidence directly states each context_lineage row carries a hash of its predecessor.
- **PASS** With hash-chained lineage, retroactive edits stop being silent, because the chain breaks.
  - The evidence directly states retroactive edits stop being silent because the chain breaks, giving both the effect and its reason.
- **FAIL** Under hash-chained lineage an operator can still change the audit, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence directly states an operator can still change the audit but not invisibly, and the claim keeps that conditional, effect-focused wording.
- **PASS** The second tamper-evidence mechanism named for the Context Store is model identity as provenance.
  - In context the second bullet under the two mechanisms is model identity as provenance, so the claim correctly identifies the second mechanism.
- **PASS** `AuthorKind.Agent` should record which model and which version asserted a claim, not merely "an agent".
  - The evidence directly says AuthorKind.Agent should record which model and which version asserted a claim, not merely 'an agent', preserving the should qualifier.
- **PASS** With model identity as provenance, a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together.
  - The evidence directly states a model swap or fine-tune becomes a visible discontinuity and pre- and post-change assertions stay distinguishable.
- **PASS** Hash-chained lineage and model identity as provenance are both cheap additions to `context_lineage`.
  - The evidence directly calls both mechanisms cheap additions to context_lineage, and the claim names those two mechanisms.
- **PASS** `context_lineage` is already append-only.
  - The evidence directly states context_lineage is already append-only, keeping the current-state qualifier.
- **FAIL** Neither hash-chained lineage nor model identity as provenance prevents capture; both make capture legible afterwards. — wrong kind (should be Behaviour)
  - The evidence directly states neither mechanism prevents capture but both make it legible afterwards, describing their effects rather than a current status.
- **PASS** Making capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence directly calls legibility afterwards the only category of defence that survives the operator being the adversary, a choice of defensive category over alternatives.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** In Continuum Engine's Context Store laws, where two laws conflict, the law with the lower number wins.
  - The evidence states directly that where two laws conflict the lower number wins, and the claim restates that precedence rule without addition.
- **FAIL** In Continuum Engine, the precedence rule that the lower-numbered law wins handles only the ordering of conflicting laws. — wrong kind (should be Behaviour)
  - The evidence says the rule handles ordering, and the following contrast with the harder shape supports that it handles only ordering, but this describes what the rule does rather than how it is built.
- **FAIL** The Context Store's precedence rule does not handle cases where every available option violates something and refusing to choose is itself a choice with consequences. — wrong kind (should be Behaviour)
  - The evidence states the precedence rule does not handle cases where every option violates something and refusing to choose is itself a choice, and the claim restates that limitation.
- **PASS** Restraint-only ethics have nothing to say about cases where every available option violates something and refusing to choose is itself a choice with consequences.
  - The evidence says restraint-only ethics have nothing to say 'there', referring to the harder shape defined in the preceding sentence, and the claim expands that reference accurately.
- **PASS** The "Do no harm" principle assumes that a null action exists.
  - The evidence states directly that 'Do no harm' assumes a null action exists, and the claim restates that assumption.
- **PASS** The trolley problem is the standing counterexample to the assumption that a null action exists.
  - The evidence calls the trolley problem the standing counterexample in the context of the preceding null-action assumption, and the claim identifies that antecedent accurately.
- **PASS** Continuum Engine has genuine trolley cases, not hypotheticals, on paths that execute on every request.
  - The evidence states the system has genuine trolley cases, not hypotheticals, on paths executing on every request, and the claim restates that present status.
- **PASS** In the Context Store's trolley cases, the lever for the Context budget case is that including entry A means excluding entry B.
  - The table row gives the Context budget lever as including entry A meaning excluding entry B, and the claim restates only that lever.
- **PASS** In the Context Store's Context budget case there is no null action, because injecting nothing is also a choice, and usually the worse one.
  - The table row and its heading give no null action for Context budget because injecting nothing is also a choice and usually worse, and the claim restates that assertion with its reason.
- **PASS** In the Context Store's trolley cases, the lever for the Retention window case is that pruning old reference events destroys record.
  - The table row gives the Retention window lever as pruning old reference events destroying record, and the claim restates only that lever.
- **PASS** In the Context Store's Retention window case there is no null action, because unbounded growth makes the store unusable, which loses everything.
  - The table row gives no null action for Retention window because unbounded growth makes the store unusable and loses everything, and the claim restates that assertion with its reason.
- **PASS** In the Context Store's trolley cases, the lever for the Erasure request case is that honouring the request destroys the record.
  - The table row gives the Erasure request lever as honouring it destroying the record, with 'it' referring to the request, and the claim expands that reference accurately.
- **PASS** In the Context Store's Erasure request case there is no null action, because refusing the request harms the person, and retaining by default is a decision, not neutrality.
  - The table row gives no null action for Erasure request because refusing harms the person and retaining by default is a decision, not neutrality, and the claim restates that assertion with its reasons.
- **PASS** In the Context Store's trolley cases, the lever for the Contested claim under budget case is that surfacing one side may be worse than surfacing neither.
  - The table row gives the Contested claim lever as surfacing one side possibly being worse than surfacing neither, and the claim restates only that lever.
- **PASS** In the Context Store's Contested claim under budget case there is no null action, because omitting both sides also removes the disagreement from view.
  - The table row gives no null action for Contested claim because omitting both removes the disagreement from view, and the claim restates that assertion with its reason.
- **PASS** In the Context Store's trolley cases, the lever for the Retrieval noise (`ε`) case is accepting occasional retrieval failure.
  - The table row gives the Retrieval noise lever as accepting occasional retrieval failure, and the claim restates only that lever.
- **PASS** In the Context Store's Retrieval noise (`ε`) case there is no null action, because determinism entrenches the ranking's own bias, as RECALL_AND_ACTIVATION §10 states.
  - The table row gives no null action for Retrieval noise because determinism entrenches the ranking's bias, cited to RECALL_AND_ACTIVATION §10, and the claim restates that assertion with its cited reason.
- **PASS** In Continuum Engine, assembly is structurally a trolley problem.
  - The evidence states directly that assembly is structurally a trolley problem, and the claim restates that structural characterization.
- **PASS** In Continuum Engine, every context is a decision about what to omit.
  - The evidence states every context is a decision about what to omit, and the claim restates that structural property of contexts without addition.
- **PASS** The Second Law of the Context Store exists to prevent omission, which is the exact harm assembly's decision about what to omit causes.
  - The evidence states omission is the exact harm the Second Law exists to prevent, in the context of contexts deciding what to omit, and the claim restates that purpose and harm.
- **PASS** The Context Store's laws are in tension with the operational reality of the system on every single request.
  - The evidence states the laws are in tension with operational reality on every single request, and the claim restates that present condition.
- **FAIL** Pretending that the Context Store's laws are not in tension with operational reality would make those laws decorative. — wrong kind (should be Behaviour)
  - The evidence says pretending otherwise would make them decorative, with 'otherwise' and 'them' referring to denying the tension and the laws, and the claim expands those references but states an effect rather than a must or must-never rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **PASS** The resolution rule of Precedence has three steps, and they apply in order.
  - Evidence gives three ordered steps for the resolution rule, and the claim states exactly that structure without adding content.
- **PASS** In the resolution rule of Precedence, the three ordered steps replace "do no harm" where harm is forced.
  - The preceding 'Three steps' sentence makes 'This' in the replacement evidence refer to those steps, matching the claim.
- **PASS** Step 1 of the resolution rule of Precedence is to prefer the reversible harm.
  - The numbered heading directly states step 1 as preferring the reversible harm.
- **PASS** Omitting an entry from one context is reversible because the next turn can include the entry.
  - Evidence gives both reversibility of omitting an entry and the next-turn inclusion reason.
- **PASS** Deleting a row is not reversible.
  - In the reversible/irreversible contrast in the section, 'Deleting a row is not' states it is not reversible.
- **PASS** Pruning an event is not reversible.
  - In the same reversible/irreversible contrast, 'Pruning an event is not' states it is not reversible.
- **PASS** Where the choice is between a loss that can be undone and one that cannot, the reversible loss must be taken, even when it is larger in the moment.
  - Evidence gives the conditional imperative to take the reversible loss even when larger, matching the claim's rule.
- **PASS** The principle of preferring the reversible harm is already load-bearing elsewhere in the design.
  - Evidence directly says this principle is already load-bearing elsewhere in the design.
- **PASS** In the design, decay is a view rather than a write.
  - Evidence directly lists decay as a view rather than a write in the design.
- **PASS** In the design, supersession appends rather than deletes.
  - Evidence directly lists supersession as appending rather than deleting.
- **PASS** Precedence makes the principle of preferring the reversible harm explicit as the tiebreaker.
  - Evidence says Precedence makes the principle explicit as the tiebreaker, and the claim identifies that principle.
- **PASS** Step 2 of the resolution rule of Precedence is to make the choice visible and never to omit silently.
  - The numbered heading directly gives both parts of step 2: make the choice visible and never omit silently.
- **FAIL** The system cannot decide which side of a trolley case is better. — wrong kind (should be Behaviour)
  - Evidence directly states the system cannot decide which trolley side is better, a present capability rather than a temporal status.
- **PASS** The system can refuse to hide that it pulled the lever.
  - Evidence directly states it can refuse to hide pulling the lever, which the claim attributes to the system.
- **PASS** An assembly that omits must say so, reporting how many candidates cleared threshold, how many were included, and on what ordering.
  - Evidence directly requires an omitting assembly to say so with the three listed reporting items.
- **PASS** A pruning pass must record what the pruning pass pruned.
  - Evidence directly requires a pruning pass to record what it pruned.
- **PASS** The step-2 requirement to make the choice visible is Law Zero as a correspondence property doing its actual work.
  - The 'This' in the evidence refers to the preceding step-2 visibility paragraph, supporting identification with Law Zero as a correspondence property.
- **FAIL** If something was lost, representing the result as complete is a misrepresentation of what is held. — wrong kind (should be Definition)
  - Evidence states the lost-something condition makes representing the result as complete a misrepresentation, which defines that correspondence failure rather than stating a must.
- **PASS** Step 3 of the resolution rule of Precedence is that where the harm is irreversible and forced, the system escalates rather than decides.
  - The numbered heading directly states step 3 as escalating rather than deciding when harm is irreversible and forced.
- **PASS** The system does not get to make an unrecoverable choice unilaterally.
  - Evidence directly states the system does not get to make an unrecoverable choice unilaterally.
- **PASS** The system gets to demand an unrecoverable decision from explicit configured policy, or from the neuromancer.
  - Evidence says it may demand one from explicit configured policy or the neuromancer, with 'one' referring to the unrecoverable decision.
- **PASS** An irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - Evidence directly ranks a silent heuristic irreversible decision as the worst outcome and gives unrecoverability and unattribution as the reasons.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, if something does not work end to end, it is not finished.
  - The evidence gives the headline rule that end-to-end failure means not finished, and the claim restates that rule without addition.
- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the rule that if something does not work end to end it is not finished.
  - The evidence says every Definition of Done ends with this item, referring to the end-to-end rule, and the claim states that scope without adding a new condition.
- **PASS** In Continuum Engine, no other item substitutes for the end-to-end item in a Definition of Done.
  - The evidence expressly says no other item substitutes for it, and the claim restates only that substitution prohibition.
- **PASS** In Continuum Engine, a change is not done merely because it is built, compiles, or its tests pass.
  - The evidence lists built, compiles and tests pass as not done, and the claim faithfully restates that none alone suffices.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done through real-path exercise, real services, stores and models, and inspection for correctness, matching the claim.
- **PASS** In Continuum Engine, every plan's last step is the proof of the change.
  - The evidence says every plan's last step is the proof, and the claim preserves that requirement in the context of proving a change.
- **PASS** In Continuum Engine, the plan's proof is carried out by launching the change as the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The evidence gives the two permitted proof methods, AppHost or user Console command or real-path integration tests, and the claim preserves the disjunction.
- **PASS** In Continuum Engine, the result of the proof must be shown.
  - The evidence says then show the result, and the claim restates that display requirement for the proof result.
- **PASS** In Continuum Engine, once a change is proven, it must be closed out.
  - The evidence places close it out after the proof step, and the claim states that subsequent close-out requirement without adding new content.
- **PASS** When closing out a change in Continuum Engine, the documentation the change affects must be updated, including each touched project's `README.md`.
  - The evidence requires updating affected documentation including each touched project's README.md, and the claim preserves both parts.
- **PASS** When closing out a change in Continuum Engine, `docs/arch/FINDINGS.md` must be updated with what is complete.
  - The evidence requires updating docs/arch/FINDINGS.md with what is complete, and the claim states exactly that.
- **PASS** When closing out a feature in Continuum Engine, the feature's journal entry must be updated.
  - The evidence lists updating the feature's journal entry in close-out, and the claim states that requirement.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The evidence states there is one entry per feature per day, and the claim restates that journaling constraint.
- **PASS** In Continuum Engine, the journal entries are in `docs/journal/JOURNAL.md`.
  - The evidence points to docs/journal/JOURNAL.md for the journal entries, supporting a location statement rather than a must-do rule.
- **PASS** In Continuum Engine, performance must be measured rather than assumed, a rule added on 2026-09-25.
  - The evidence gives the Measured, not assumed heading dated 2026-09-25, and the claim restates it as a measurement requirement with that date.
- **PASS** In Continuum Engine, a core critical feature has a BenchmarkDotNet benchmark of its functions.
  - The evidence states a core critical feature has a BenchmarkDotNet benchmark of its functions, and the claim preserves that requirement.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark that runs from the Console.
  - The evidence states a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console, and the claim preserves both conditions.
- **FAIL** In Continuum Engine, all benchmark code lives in one project, `src/Core/Utilities/Continuum.Benchmarks`. — wrong kind (should be Design)
  - The evidence describes where all benchmark code lives, a single named project, which is a structural placement statement.
- **PASS** In Continuum Engine, the Console only parses, composes and prints.
  - The evidence restricts the Console to parsing, composing and printing, matching the claim's only restriction.
- **PASS** In Continuum Engine, benchmark results are checked in — `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark — so they can't be lost again.
  - The evidence says results are checked in at the named locations so they cannot be lost again, and the claim preserves location and reason.
- **PASS** In Continuum Engine, benchmark results are checked in as `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark.
  - The evidence gives the same checked-in locations for benchmark results, and the claim states that location requirement without the reason.
- **FAIL** In Continuum Engine, a benchmark run's files go to `docs/benchmarks/<benchmark>/<runtime>/`, for example `durable-inference/vllm/`. — wrong kind (should be Design)
  - The evidence states run files go to the templated docs/benchmarks path with the durable-inference/vllm example, matching the claim.
- **PASS** In Continuum Engine, a benchmark run's raw data is moved to `../thread-unsafe` for analysis.
  - The evidence states raw data is moved to ../thread-unsafe for analysis, and the claim states that movement requirement.
- **PASS** In Continuum Engine, each benchmark's `RESULTS.md`, summary and note stays in `docs/benchmarks`.
  - The evidence states each RESULTS.md, summary and note stays here in the benchmark results location, and the claim preserves that retention requirement at broader docs/benchmarks scope.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence expressly allows deferral when the user asks, and the claim preserves that conditional permission.
- **PASS** In Continuum Engine, a missing benchmark goes into `docs/arch/FINDINGS.md`, so it is never silently skipped.
  - The evidence requires a missing benchmark to go into docs/arch/FINDINGS.md so it is never silently skipped, and the claim preserves location and reason.
- **PASS** In Continuum Engine, a benchmark study follows `docs/benchmarks/BRIEF.md`.
  - The evidence says a benchmark study follows docs/benchmarks/BRIEF.md, and the claim states that governing-document requirement.
- **PASS** In a Continuum Engine benchmark study, settings must be matched and every difference written down before the first run.
  - The evidence lists matched settings and every difference written down before the first run as part of following BRIEF.md, and the claim preserves that combined pre-run requirement.
- **PASS** In a Continuum Engine benchmark study, every address is pinned to an IP.
  - The evidence lists every address pinned to an IP in the benchmark-study requirements, and the claim states only that requirement.
- **PASS** In a Continuum Engine benchmark study, each runtime is alone on the card.
  - The evidence lists each runtime alone on the card in the benchmark-study requirements, and the claim states only that requirement.
- **PASS** In a Continuum Engine benchmark study, loggers run throughout.
  - The evidence lists loggers running throughout in the benchmark-study requirements, and the claim states only that requirement.
- **PASS** In a Continuum Engine benchmark study, every run is kept.
  - The evidence lists every run kept in the benchmark-study requirements, and the claim states only that requirement.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in `LOCAL_LLM.md`.
  - The evidence requires anything touching a model to pass the four conditions in LOCAL_LLM.md, and the claim states that requirement without enumerating the conditions.
- **PASS** In Continuum Engine, the four conditions for anything touching a model are preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence enumerates the four model-touching conditions after the colon, and the claim lists exactly those four as a single set.
- **PASS** In Continuum Engine, if something could not be run end to end, that must be said.
  - The evidence says if it could not be run end to end, say so, and the claim restates that disclosure requirement.
- **PASS** In Continuum Engine, something that could not be run end to end is reported as unfinished, stating what was not run, why, and what it would take.
  - The evidence requires reporting it as unfinished with what was not run, why and what it would take, and the claim preserves that report content.
- **PASS** In Continuum Engine, "most of it" is never rounded up to "done".
  - The evidence prohibits rounding most of it up to done, and the claim states that prohibition.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence states a component with no callers is not a working system, a general criterion rather than a statement about a specific component today.

**Missed**
- The Definition of Done is above every other rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** Under Continuum Engine's Layer Isolation rules, dependencies flow Hosts → Services → Repos/Clients → external libs.
  - The quoted dependency-direction line states exactly the Hosts → Services → Repos/Clients → external libs flow the claim asserts.
- **PASS** Under Continuum Engine's Layer Isolation rules, layers must never be skipped.
  - The quoted 'No layer skipping' statement supports the claim that layers must never be skipped.
- **PASS** Repo types, the records from Core/Repos/, never leak past the service layer.
  - The evidence states repo types from Core/Repos/ never leak past the service layer, exactly as claimed.
- **PASS** In Continuum Engine, services consume repo types internally but return their own DTOs when the shape diverges.
  - The evidence states services consume repo types internally and return their own DTOs when the shape diverges, matching the claim.
- **PASS** When repo and service shapes are identical early on, services may return repo types temporarily.
  - The evidence allows services to return repo types temporarily when shapes are identical early on, which is all the claim asserts.
- **PASS** The host must never expose repo types, even when services return repo types temporarily because shapes are identical early on.
  - The evidence states the host must never expose repo types even in the temporary identical-shape case, matching the claim.
- **PASS** Service types, the records from Core/Services/, are the domain model.
  - The evidence defines service types from Core/Services/ as the domain model, exactly as claimed.
- **PASS** Hosts consume service types, the records from Core/Services/ that form the domain model.
  - In context, 'these' refers to the service types just defined as the domain model, so the evidence supports hosts consuming them.
- **PASS** Client types, the DTOs from Core/Clients/, are the API contract.
  - The evidence defines client types from Core/Clients/ as the API contract, exactly as claimed.
- **PASS** Hosts reference client projects and return client DTOs from route handlers.
  - The evidence states hosts reference client projects and return client DTOs from route handlers, exactly as claimed.
- **PASS** The host is the mapping layer, mapping service types to client DTOs.
  - The evidence states the host is the mapping layer from service types to client DTOs, matching the claim.
- **PASS** Hosts depend on Clients for shared request/response contracts.
  - The evidence states hosts depend on Clients for shared request/response contracts, exactly as claimed.
- **PASS** The API and its typed HTTP client use the exact same types.
  - The evidence states the API and its typed HTTP client use the exact same types, exactly as claimed.
- **PASS** In Continuum Engine, the host must contain no duplicate DTOs.
  - The evidence prohibits duplicate DTOs in the host, which the claim faithfully restates as a must-not rule.
- **PASS** Enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums.
  - The evidence states enums live in Enums.cs in the owning project, typically Core/Repos/ for domain enums, matching the claim.
- **PASS** Domain enums typically live in the Enums.cs file in Core/Repos/.
  - The evidence's typical Core/Repos/ location for domain enums in Enums.cs supports the narrower claim, preserving 'typically'.
- **PASS** Higher layers reference enums via project dependency.
  - In context, 'them' refers to enums, so the evidence supports higher layers referencing enums via project dependency.
- **PASS** Route handlers in Hosts/ map between layers.
  - The evidence assigns mapping between layers to route handlers in Hosts/, exactly as claimed.
- **PASS** Services never reference client DTOs.
  - The evidence states services never reference client DTOs, exactly as claimed.
- **PASS** Clients never reference repo types.
  - The evidence states clients never reference repo types, exactly as claimed.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** Continuum Engine targets .NET 10 / C# 14.0.
  - Evidence states the .NET 10 / C# 14.0 target and the claim states only that target, so it is sound.
- **PASS** In Continuum Engine, code never targets older frameworks than .NET 10 / C# 14.0.
  - Evidence prohibits targeting older frameworks and the claim restates that prohibition, so it is sound.
- **PASS** In Continuum Engine, only Dapper and Npgsql may be used for data access.
  - Evidence says Dapper + Npgsql only and the claim states that exclusivity for data access, so it is sound.
- **PASS** In Continuum Engine, all SQL is parameterized, co-located, and never concatenated.
  - Evidence lists parameterized, co-located and never concatenated SQL in one rule statement, so the combined claim is sound.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - Evidence directs editing the CREATE in 00_init or the row in 01_seed and the claim gives both locations, so it is sound.
- **PASS** In Continuum Engine, an update script is never added for a schema or seed change.
  - Evidence says never add an update script in the schema/seed-change context and the claim restates that prohibition, so it is sound.
- **PASS** An existing database doesn't re-run an edited init script because DbUp journals scripts by name.
  - Evidence attributes non re-running to DbUp journaling scripts by name and the claim states that mechanism, so it is sound.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script, as described in `Continuum.AppHost/README.md`.
  - Evidence says rebuild the dev database to apply an edited script and points to the README, so the claim is sound.
- **PASS** The Continuum Engine dev database's data is disposable, and is dropped after extraction tests anyway.
  - Evidence says the data is disposable and is dropped after extraction tests, so the claim restates both facts, so it is sound.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - Evidence requires the init scripts alone to build the current database and the claim states that requirement, so it is sound.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - Evidence says existing update scripts get folded in and deleted and the claim states that disposition, so it is sound.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - Evidence states Temporal workflows are deterministic and the claim states only that, so it is sound.
- **PASS** In Continuum Engine, non-determinism occurs only inside Activities.
  - Evidence states non-determinism only inside Activities and the claim restates that restriction, so it is sound.
- **PASS** In Continuum Engine, a client never sees a Redis key.
  - Evidence says clients never see Redis keys and the claim states that prohibition, so it is sound.
- **PASS** In Continuum Engine, clients receive only Gateway URLs and attach tokens.
  - Evidence says clients see only Gateway URLs plus attach tokens and the claim states that exclusivity, so it is sound.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - Evidence states gateways never call inference providers and the claim restates that prohibition, so it is sound.
- **PASS** In Continuum Engine, only Workers execute inference.
  - Evidence states only Workers execute inference and the claim restates that restriction, so it is sound.
- **PASS** In Continuum Engine, Span-based CommunityToolkit overloads are preferred.
  - Evidence says prefer Span-based overloads and the claim states that preference, so it is sound.
- **FAIL** In Continuum Engine, CommunityToolkit use is zero-copy, with no intermediate byte arrays. — unfaithful, wrong kind (should be Design)
  - Evidence gives zero-copy with no intermediate byte arrays as the Span-based property but the claim asserts it for CommunityToolkit use in general, overgeneralising the evidence.
- **PASS** In Continuum Engine, new code that touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching must have a BenchmarkDotNet benchmark written for it.
  - Evidence requires a BenchmarkDotNet benchmark when new code touches hot or allocation-sensitive paths and the claim retains that condition, so it is sound.
- **FAIL** In Continuum Engine, a BenchmarkDotNet benchmark comparing candidate approaches is written in `src/Core/Utilities/Continuum.Benchmarks`. — not standalone
  - Evidence places the hot-path benchmark in the stated directory but the claim drops the hot-path condition that limits when that applies, so it is not standalone.
- **PASS** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` move into `src/Core/Utilities/Continuum.Benchmarks` as they are touched.
  - Evidence says older suites move to the new location as they are touched and the claim states that intended future move, so it is sound.
- **PASS** In Continuum Engine, benchmarks use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - Evidence says to use MemoryDiagnoser and ShortRunJob to measure allocations empirically and the claim states that benchmark configuration, so it is sound.
- **PASS** In Continuum Engine, the benchmark is committed alongside the code so that the decision is reproducible.
  - Evidence says commit the benchmark alongside the code so the decision is reproducible and the claim restates that, so it is sound.
- **PASS** In Continuum Engine, gut feel is not evidence; numbers are.
  - Evidence says gut feel is not evidence and numbers are and the claim restates that principle, so it is sound.
- **PASS** A parameter is never fitted on a metric that a weaker setting improves for free, because recall rises monotonically as a retrieval threshold falls, so fitting on recall alone drives the threshold until the gate stops firing.
  - Evidence gives the fitting prohibition with the recall/threshold reason and the claim states the rule and its reason, so it is sound.
- **PASS** Fitting on recall alone drives the retrieval threshold until the gate stops firing, and the headline number improves while the mechanism beneath it dies.
  - Evidence states recall-only fitting drives the threshold, improves the headline number and kills the mechanism and the claim states that behaviour, so it is sound.
- **PASS** In Continuum Engine, a parameter is fitted on a balanced objective of recall and correct abstention.
  - Evidence says fit on a balanced objective of recall and correct abstention and the claim states that, so it is sound.
- **PASS** Where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - Evidence says apply an invariant as an admissibility filter over the grid rather than judging cells by eye and the claim restates that, so it is sound.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - Evidence states the top-scoring configuration was rejected on 2026-09-21 for failing cold-start reachability by 0.08 units, so the claim is sound.
- **PASS** The configuration rejected on 2026-09-21 would have been judged wrong as a judgement call.
  - Evidence says as a judgement call it would have been judged wrong and the claim states that counterfactual assessment, so it is sound.
- **PASS** In Continuum Engine, the primary source must be read and not summarised.
  - Evidence says read the primary source and do not summarise it and the claim restates that obligation, so it is sound.
- **FAIL** A search summary is not a citation. — wrong kind (should be Definition)
  - Evidence states a search summary is not a citation, defining what counts as a citation rather than stating a must/must-not rule, so the kind is Definition.
- **PASS** On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed.
  - Evidence states four primary sources were worked from summaries on 2026-09-21 because no PDF text extractor was installed, so the claim is sound.
- **PASS** After `pdftotext -layout` was installed, the re-read of the four primary sources overturned five claims, three of which were about this codebase's own activation spec.
  - Evidence says installing pdftotext -layout led to a re-read overturning five claims, three about the activation spec, so the claim is sound.
- **FAIL** In Continuum Engine, `pdftotext` is available and must be used to read papers. — not atomic, wrong kind (should be Rule)
  - Evidence states pdftotext is available and says use it, but the claim merges availability with a must-use obligation, so it combines two kinds and is not atomic.
- **PASS** In Continuum Engine, a paper that is not already in `docs/research/` is fetched with `curl -sk`.
  - Evidence says curl -sk the paper if it is not already in docs/research and the claim states that, so it is sound.
- **PASS** When a source genuinely cannot be read, the claim is marked as secondary and the reason is said, so the recheck list already exists when access arrives.
  - Evidence says mark an unreadable source secondary and say why so the recheck list exists, and the claim states the rule and its reason, so it is sound.
- **PASS** An example model's settings are never quoted as an architecture default.
  - Evidence prohibits quoting an example model's settings as an architecture default and the claim restates that, so it is sound.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`.
  - Evidence lists the ACT-R tutorial values for :rt, :ans and :lf and the claim lists the same mapping, so it is sound.
- **FAIL** The architecture defaults are `0.0`, `nil` and `1.0`. — not standalone
  - Evidence gives the architecture defaults in order after the tutorial parameters but the claim omits the parameter-to-value mapping, so it cannot be read alone.
- **PASS** Multiple secondary sources repeat the tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around.
  - Evidence states secondary sources repeat tutorial numbers as canonical and the error propagates silently into fitted constants, so the claim is sound.
- **PASS** Defaults come from the reference manual or the source, never from a worked example.
  - Evidence says defaults come from the reference manual or source, never from a worked example, and the claim restates that, so it is sound.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - Evidence prohibits an evaluation corpus containing documents describing the evaluation and the claim states that prohibition, so it is sound.
- **PASS** Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the inflation is invisible.
  - Evidence states such documents score as gold when searched and the inflation is invisible, so the claim states that behaviour, so it is sound.
- **PASS** A results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - Evidence states a results table in docs/research/memory overstated recall by 8 points for an entire session, so the claim is sound.
- **PASS** Hand-maintained exclusion lists do not work, because the contaminating document is always written after the list.
  - Evidence says hand-maintained exclusion lists do not work because the contaminating document is always written after the list, so the claim states the rejected alternative and its reason, so it is sound.
- **FAIL** The rule is enforced in code: the run fails if any corpus section mentions an arm or probe identifier. — not standalone
  - Evidence says enforce the corpus rule in code by failing the run on an arm or probe mention but the claim refers only to 'the rule' without naming it, so it is not standalone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **PASS** In Continuum Engine's build infrastructure, `Directory.Build.props` centralizes TFM, nullable, implicit usings and `<Version>`.
  - The evidence lists Directory.Build.props centralizing TFM, nullable, implicit usings and <Version>, and the claim restates exactly that with a full subject.
- **PASS** In Continuum Engine, csproj files must not duplicate the TFM, nullable, implicit usings and `<Version>` settings centralized in `Directory.Build.props`.
  - In the bullet context, 'Do not duplicate in csproj files' refers to the centralized items, and the claim restates that prohibition for csproj files.
- **FAIL** In the Continuum Engine build, analyzers are errors, so the build has zero warnings. — wrong kind (should be Design)
  - The evidence describes analyzer-error build configuration resulting in zero warnings rather than stating a must or must-not imperative, so it is a design description.
- **PASS** The Continuum Engine build sets `AnalysisLevel latest-recommended`, `EnforceCodeStyleInBuild` and `TreatWarningsAsErrors`, so the build has zero warnings.
  - The evidence names AnalysisLevel latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors with the zero-warning result, and the claim restates those settings and result.
- **PASS** In Continuum Engine, code fixes what an analyzer rule flags.
  - The evidence says 'Fix what a rule flags' and the claim preserves that single fixing requirement for Continuum Engine.
- **PASS** In Continuum Engine, where a rule is wrong for one site, the rule is suppressed at that site with a justification, using `[SuppressMessage(..., Justification = ...)]` or a scoped `#pragma`.
  - The evidence specifies single-site suppression with justification via SuppressMessage or a scoped pragma, and the claim restates only that part.
- **PASS** In Continuum Engine, only a rule wrong for the whole repo goes in `.editorconfig`, and it goes there with a comment.
  - The evidence limits .editorconfig entries to rules wrong for the whole repo and requires a comment, and the claim restates that restriction and qualifier.
- **PASS** In Continuum Engine, tests pass `TestContext.Current.CancellationToken` (xUnit1051).
  - The evidence states tests pass TestContext.Current.CancellationToken for xUnit1051, and the claim restates that requirement with the analyzer identifier.
- **FAIL** In Continuum Engine, `Directory.Packages.props` provides central package management. — wrong kind (should be Behaviour)
  - The evidence identifies Directory.Packages.props with central package management, and the claim states that same function.
- **PASS** In Continuum Engine, all NuGet package versions live in `Directory.Packages.props`.
  - In context, 'All NuGet versions live here' refers to Directory.Packages.props, and the claim states that location restriction.
- **PASS** In Continuum Engine, `Test.Build.props` is auto-imported for `*.Test`, `*.Tests` and `*.Testing` projects.
  - The evidence says Test.Build.props is auto-imported for *.Test, *.Tests and *.Testing, and the claim restates those suffixes.
- **FAIL** In Continuum Engine, `Test.Build.props` provides `xunit.v3`, NSubstitute, coverlet, `OutputType=Exe`, and `global using Xunit`. — wrong kind (should be Behaviour)
  - The evidence lists what Test.Build.props provides, so the claim answers what the subject provides rather than how it is built.
- **PASS** In Continuum Engine, a test csproj must not manually add the packages and settings that `Test.Build.props` provides.
  - In context, 'Do not add these to a test csproj manually' refers to the Test.Build.props provisions, and the claim restates that prohibition.
- **PASS** Continuum Engine test projects use neither `Microsoft.NET.Test.Sdk` nor a VS runner because xunit.v3 test projects are self-executing.
  - The evidence prohibits Microsoft.NET.Test.Sdk and a VS runner because xunit.v3 projects are self-executing, and the claim preserves the prohibition with its stated reason.
- **FAIL** In Continuum Engine, xunit.v3 test projects are self-executing. — wrong kind (should be Behaviour)
  - The evidence states xunit.v3 test projects are self-executing, and the claim restates that property of how they run.
- **PASS** In Continuum Engine, `global.json` pins the .NET SDK band.
  - The evidence says global.json pins the .NET SDK band, and the claim restates that pinning function.
- **PASS** In Continuum Engine, documentation must not quote a specific SDK or package version.
  - The evidence prohibits quoting a specific SDK or package version in documentation, and the claim restates that prohibition.
- **PASS** In Continuum Engine, the live SDK and package version values are read from `global.json` and `Directory.Packages.props`.
  - The evidence directs readers to global.json and Directory.Packages.props for live values, and the claim states those sources without adding a condition.
- **PASS** In Continuum Engine, code prefers the latest stable release of every package.
  - The evidence says to prefer the latest stable release of every package, and the claim preserves that preference as a project practice.
- **FAIL** Continuum Engine prefers the latest stable release of every package because the project tracks cutting edge deliberately. — wrong kind (should be Rule)
  - The evidence gives a preference rule with the reason that the project tracks cutting edge deliberately, not a statement of why the subject exists, so it is a rule with its reason.
- **PASS** In Continuum Engine, package versions are bumped in `Directory.Packages.props` only, never per-project.
  - The evidence says to bump in Directory.Packages.props only and never per-project, and the claim restates that location restriction.
- **PASS** In Continuum Engine, `.editorconfig` enforces indent style, braces (`true:error`), file-scoped namespaces, `var` preference and using placement.
  - The evidence lists the indent, brace, namespace, var and using-placement rules enforced by .editorconfig, and the claim restates that enforcement list.
- **PASS** In Continuum Engine, `nuget.config` holds NuGet feed configuration.
  - The evidence identifies nuget.config as holding NuGet feed configuration, and the claim restates that role.
- **PASS** In Continuum Engine, versioning is pure semver only, such as `0.1.0`.
  - The evidence says versioning is pure semver only and gives 0.1.0, and the claim restates that restriction with the same example.
- **PASS** In Continuum Engine, versions never carry `-dev`, `-rc` or `-beta` suffixes.
  - The evidence prohibits -dev, -rc and -beta suffixes, and the claim restates that prohibition for versions.
- **PASS** In Continuum Engine, `scripts/` contains `sync-refs.ps1` and `sync-refs.sh`.
  - The evidence places sync-refs.ps1 and sync-refs.sh under scripts/, and the claim restates those contents.
- **PASS** In Continuum Engine, `sync-refs.ps1` and `sync-refs.sh` synchronize upstream reference repos into `_ref/`.
  - The evidence states the two sync-refs scripts synchronize upstream reference repos into _ref/, and the claim restates that behaviour.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** In client-side relay consumption, the lifecycle has three phases: Connect, then Run, then Dispose.
  - The evidence states the three-phase lifecycle as Connect → Run → Dispose, and the claim asserts exactly that sequence for client-side relay consumption.
- **PASS** In client-side relay consumption, `Channel<T>` bridges transport callbacks into async processing.
  - The evidence states that `Channel<T>` bridges transport callbacks into async processing, and the claim asserts the same function in client-side relay consumption.
- **PASS** In client-side relay consumption, completion is determined by counting terminal events.
  - The evidence instructs counting terminal events to determine completion, and the claim asserts that completion is determined by counting terminal events.
- **PASS** In client-side relay consumption, completion must never be determined by waiting for the channel or transport to close.
  - The evidence instructs not to wait for channel or transport close, and the claim restates that prohibition as never determining completion by waiting for either to close.
- **FAIL** In client-side relay consumption, the transport connection owner implements `IAsyncDisposable`. — wrong kind (should be Design)
  - The evidence states that the transport connection owner implements `IAsyncDisposable`, and the claim asserts only that implementation without adding the separate field-storage assertion.
- **FAIL** In client-side relay consumption, the transport connection owner stores the connection and the subscription as fields. — wrong kind (should be Design)
  - The evidence states to store connection and subscription as fields for the transport connection owner, and the claim asserts only that field-storage part.
- **PASS** In client-side relay consumption, send and receive are fully decoupled via `Task.WhenAll`.
  - The evidence states that send and receive are fully decoupled via `Task.WhenAll`, and the claim asserts the same decoupling mechanism.
- **PASS** In client-side relay consumption, send does not block receive, and receive does not block send.
  - The evidence states that neither send nor receive blocks the other, and the claim expands that single mutual non-blocking statement into both directions.
- **PASS** The reference implementation for client-side relay consumption is `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`.
  - The evidence gives the reference path `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`, and the claim identifies it as the reference implementation for client-side relay consumption.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine, when something isn't working end-to-end you decompose first and never guess, instead of keeping the full system restarted in hope of different output.
  - Evidence states 'Decompose first, guess never' and not to keep restarting hoping for different output, which the claim restates with its end-to-end condition.
- **PASS** In Continuum Engine, the developer writes the smallest possible integration test that isolates the suspect layer.
  - Evidence directly prescribes writing the smallest possible integration test that isolates the suspect layer, exactly as claimed.
- **PASS** In Continuum Engine, the test that finds the bug in 2 seconds is always better than the 47th AppHost restart.
  - Evidence directly compares the 2-second bug-finding test as always better than the 47th AppHost restart, with no added content in the claim.
- **PASS** In Continuum Engine, the developer uses the integration test harness that already exists rather than building another.
  - Evidence says the harness exists and to use it; the claim's 'rather than building another' is a reasonable restatement of using the existing harness, not a new prohibition stated elsewhere.
- **PASS** `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure.
  - Evidence directly states Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure, exactly as claimed.
- **PASS** In Continuum Engine, the developer writes a focused test against the specific layer that's failing.
  - Evidence directly prescribes writing a focused test against the specific failing layer, exactly as claimed.
- **PASS** In Continuum Engine, the developer runs the focused integration test written against the failing layer.
  - In sequence, 'Run it' refers to the focused test just written against the failing layer, which the claim resolves explicitly.
- **PASS** In Continuum Engine, the developer reads the assertion failure produced by the focused integration test.
  - In sequence, 'Read the assertion failure' follows running the focused test, which the claim identifies explicitly.
- **PASS** In Continuum Engine, the developer fixes the code after reading the assertion failure.
  - In sequence, 'Fix the code' follows reading the assertion failure, which the claim preserves as its ordering.
- **PASS** In Continuum Engine, a workflow that isn't processing is debugged by stripping the stack: the developer must not debug through Console → API → Temporal → Worker.
  - Evidence prescribes stripping the stack and not debugging through Console to API to Temporal to Worker when a workflow is not processing, as claimed.
- **FAIL** In Continuum Engine, the developer connects a `TemporalClient` directly, starts a workflow, signals it and queries it. — wrong kind (should be Rule)
  - Evidence imperatively prescribes connecting a TemporalClient directly and starting, signalling and querying a workflow, which is a prescribed procedure rather than a description of system behaviour.
- **PASS** In Continuum Engine, if the workflow works when driven directly by a `TemporalClient`, the problem is upstream of the workflow.
  - In context, 'If that works' refers to driving the workflow directly, and the claim correctly restates that the problem is then upstream.
- **PASS** In Continuum Engine, if the workflow fails when driven directly by a `TemporalClient`, the problem is in the workflow itself.
  - In context, 'If it doesn't' refers to the direct TemporalClient drive failing, and the claim correctly restates that the problem is then in the workflow.
- **PASS** In Continuum Engine, debugging strips the stack by binary search rather than by full-stack prayer.
  - Evidence directly chooses binary search over full-stack prayer, as the claim restates in the context of stripping the stack.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** The Continuum Engine's Coding Rules reference points to docs/STRUCTURE.md for the project layout.
  - The evidence labels docs/STRUCTURE.md as 'Project layout' and the claim restates exactly that pointer within the Continuum Engine Coding Rules reference, so it is sound.
- **PASS** In Continuum Engine, the reference repos are listed in docs/REFS.md.
  - The evidence labels docs/REFS.md as 'Reference repos' and the claim restates exactly that location within Continuum Engine, so it is sound.
- **PASS** In Continuum Engine, local models are documented in docs/models/LOCAL_LLM.md.
  - The evidence labels docs/models/LOCAL_LLM.md as 'Local models' and the claim restates exactly that documentation location within Continuum Engine, so it is sound.
- **PASS** In Continuum Engine, the architecture is documented in docs/arch/MILESTONE_00.md.
  - The evidence labels docs/arch/MILESTONE_00.md as 'Architecture' and the claim restates exactly that documentation location within Continuum Engine, so it is sound.

