# Judgement — 1

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** In the Laws of the Context Store, precedence between Law Zero and the four laws must be handled precisely, because it is the part Asimov got wrong. — unfaithful
  - The evidence says only that 'this' is what Asimov got wrong and is worth being precise about, whereas the claim upgrades that wording to a mandatory rule about precedence between Law Zero and the four laws.
- **PASS** Asimov's Zeroth Law said to protect humanity above protecting any individual.
  - The evidence defines Asimov's Zeroth Law as protecting humanity above protecting any individual, and the claim asserts exactly that definition without adding anything.
- **FAIL** Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good. — not atomic
  - The evidence states both that Asimov's Zeroth Law was added as an upgrade and that it promptly licensed robots to harm people for the greater good, but the claim joins those two distinct assertions into one claim.
- **PASS** In the Laws of the Context Store, a spirit that can override rules is not a spirit.
  - The evidence states that a spirit that can override rules is not a spirit, and the claim asserts exactly that definition.
- **PASS** In the Laws of the Context Store, a spirit that can override rules is a rule with unbounded scope.
  - The evidence says the overriding spirit is a rule with unbounded scope, and the claim asserts exactly that identification for a spirit that can override rules.
- **PASS** In the Laws of the Context Store, a spirit that can override rules will be used to justify anything.
  - The evidence states that the overriding spirit will be used to justify anything, and the claim asserts exactly that consequence for a spirit that can override rules.
- **PASS** In the Laws of the Context Store, the four laws are binding.
  - The evidence states that the four laws are binding, and the claim asserts exactly that for the Laws of the Context Store.
- **PASS** Law Zero never authorises breaking one of the four laws.
  - The evidence states that Law Zero never authorises breaking one of the four laws, and the claim asserts exactly that while keeping 'never'.
- **PASS** Law Zero governs the space that the four laws do not reach.
  - The evidence states that Law Zero governs the space the laws do not reach, and the claim asserts exactly that scope for Law Zero relative to the four laws.
- **PASS** If Law Zero's spirit ever seems to require violating one of the four laws, that is a signal the law is wrong and should be amended deliberately, in the open.
  - The evidence gives the signal that the law is wrong when Law Zero's spirit seems to require violating it and prescribes deliberate amendment in the open, and the claim asserts that rule and its reason while keeping 'seems' and 'should'.
- **PASS** In the Laws of the Context Store, a law that Law Zero's spirit seems to require violating must never be circumvented in the name of a higher good.
  - The evidence adds that in the same situation a law must never be circumvented in the name of a higher good, and the claim asserts exactly that prohibition while keeping the 'seems to require violating' condition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** Under the Context Store's Second Law — Reachability, no claim may be made permanently unretrievable, except where the First Law's cascade removes the claim entirely at a user's request.
  - The quoted law states exactly that no claim may be made permanently unretrievable except for First Law cascade removal at a user's request, and the claim restates that rule without addition.
- **PASS** Under the Context Store's Second Law — Reachability, the sole exception is where the First Law's cascade removes the claim entirely at a user's request.
  - The quoted law's except clause identifies the First Law cascade removal at a user's request as the exception, and the claim's use of sole restates that excepted case without adding a distinct condition.
- **PASS** Under the Context Store's Second Law — Reachability, preservation without reachability is a sealed vault: the claim is kept but cannot be reached.
  - The evidence calls preservation without reachability a sealed vault, and the claim unpacks that metaphor as kept but unreachable without introducing a new fact.
- **PASS** Under the Context Store's Second Law — Reachability, a claim that cannot be retrieved has been deleted in every sense that matters.
  - The evidence states verbatim that a claim that cannot be retrieved has been deleted in every sense that matters, and the claim repeats that equivalence.
- **FAIL** Under the Context Store's Second Law — Reachability, preservation is not enough, because a claim that cannot be retrieved has been deleted in every sense that matters. — unsupported, unfaithful, wrong kind (should be Definition)
  - The quoted evidence states only that an unretrievable claim has been deleted in every sense that matters, while the claim adds the unstated general assertion that preservation is not enough and frames it as a Rule.
- **PASS** Under the Context Store's Second Law — Reachability, a `β` floor inside the base-level log `B_i` keeps activation asymptoting, never letting it run to −∞.
  - The table row gives a β floor inside the base-level log with activation asymptoting and never running to −∞, located at B_i, and the claim combines that mechanism, effect, and location accurately.
- **PASS** Under the Context Store's Second Law — Reachability, the `β` floor that keeps activation asymptoting lives inside the base-level log `B_i`.
  - The table row places the β floor inside the base-level log at B_i and says it makes activation asymptote, and the claim states only that placement and effect.
- **PASS** Under the Context Store's Second Law — Reachability, the ceiling at `ceiling(i)` is `min(raw, ceiling)`.
  - The table row defines the ceiling as min(raw, ceiling) with Where given as ceiling(i), and the claim restates that formula and location.
- **PASS** Under the Context Store's Second Law — Reachability, the ceiling `min(raw, ceiling)` caps how high a claim goes and never pushes it below τ.
  - The table row says the min(raw, ceiling) ceiling caps how high a claim goes and never pushes it below τ, and the claim repeats both limits accurately.
- **PASS** Under the Context Store's Second Law — Reachability, the ceiling that caps a claim's rise and never pushes it below τ is enforced at `ceiling(i)`.
  - The table row describes the ceiling's cap and τ floor behaviour and gives ceiling(i) as its Where, and the claim identifies that ceiling by those behaviours and places it at ceiling(i).
- **PASS** Under the Context Store's Second Law — Reachability, candidate generation is unthresholded and union-based so that a dormant claim still reaches scoring.
  - The table row says candidate generation is unthresholded and union-based so a dormant claim still reaches scoring, and the claim repeats that design and its reason.
- **PASS** Under the Context Store's Second Law — Reachability, the unthresholded, union-based candidate generation is described in RECALL_AND_ACTIVATION §3.
  - The table row's Where link points to RECALL_AND_ACTIVATION §3 for the unthresholded union-based candidate generation, and the claim states only that source location.
- **PASS** Under the Context Store's Second Law — Reachability, an unthresholded deliberate-search path exists alongside gated recall.
  - The table row states an unthresholded deliberate-search path exists alongside gated recall, and the claim repeats that existence accurately.
- **PASS** Under the Context Store's Second Law — Reachability, the unthresholded deliberate-search path that exists alongside gated recall is `SearchCorpusAsync`.
  - The table row gives SearchCorpusAsync as the Where for the unthresholded deliberate-search path alongside gated recall, and the claim identifies that path accordingly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability

- **PASS** Under the Context Store's Third Law — Contestability, any claim may be contradicted by any author.
  - The evidence directly states any claim may be contradicted by any author, and the claim restates that permission without adding or strengthening it.
- **PASS** Under the Context Store's Third Law — Contestability, contradiction is always surfaced and never silently resolved.
  - The evidence directly states contradiction is always surfaced and never silently resolved, and the claim restates both aspects of that single surfacing rule.
- **PASS** Under the Context Store's Third Law — Contestability, a correction competes on at least equal footing with what it corrects.
  - The evidence directly states a correction competes on at least equal footing with what it corrects, and the claim restates that requirement exactly.
- **PASS** Under the Context Store's Third Law — Contestability, weakness is surfaced on the same terms as contradiction.
  - The evidence states weakness is surfaced on the same terms as contradiction before elaborating its types, and the claim restates only that first assertion.
- **PASS** Under the Context Store's Third Law — Contestability, a claim that is thin, ungrounded, unexamined or of unknown currency must be presented as such.
  - The evidence states a thin, ungrounded, unexamined or unknown-currency claim must be presented as such, and the claim restates that requirement and list exactly.
- **PASS** Reachability without contestability means the dominant view can be found but never displaced.
  - The evidence defines reachability without contestability as finding the dominant view but never displacing it, and the claim restates that definition.
- **FAIL** Under the Context Store's Third Law — Contestability, contradiction is enforced by `CONTRADICTS` edges, with retrieval returning both sides flagged `Contested`, at R4. — not atomic
  - The evidence lists two distinct mechanisms, CONTRADICTS edges and retrieval returning both sides flagged Contested at R4, but the claim bundles those separate answers into one assertion.
- **PASS** Under the Context Store's Third Law — Contestability, `EntryKind.Correction` inherits at minimum the band of what it corrects, enforced at `ceiling(i)`.
  - The evidence states EntryKind.Correction inherits at minimum the band of what it corrects at ceiling(i), and the claim restates that inheritance mechanism and location.
- **PASS** Under the Context Store's Third Law — Contestability, supersession requires a superseding entry that is itself scored by the same rules, enforced at R5.
  - The evidence states supersession requires a superseding entry itself scored by the same rules at R5, and the claim restates that requirement and location.
- **PASS** Under the Context Store's Third Law — Contestability, corroboration requires independent authors, enforced at R3.
  - The evidence states corroboration requires independent authors at R3 with a volume reason, and the claim restates the requirement and location without adding or strengthening it.
- **PASS** Corroboration requires independent authors under the Context Store's Third Law — Contestability so that contestation cannot be drowned by volume.
  - The evidence states corroboration requires independent authors at R3 so contestation cannot be drowned by volume, and the claim restates both the rule and its reason.
- **FAIL** Under the Context Store's Third Law — Contestability, concreteness deficits are computed and returned with every result, enforced at R7. — wrong kind (should be Behaviour)
  - The evidence states concreteness deficits are computed and returned with every result at R7, and the claim restates that observable return behaviour without adding or strengthening it.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the Context Store, not everything is equally replaceable.
  - The evidence states that not everything in the store is equally replaceable, and the claim restates that first clause without addition.
- **PASS** The Four Laws treat everything in the Context Store as if it were equally replaceable.
  - The evidence says the Four Laws treat it as if it were equally replaceable, and the claim makes that implicit comparison explicit.
- **PASS** In the Context Store, content is divided into three tiers according to what survives a rebuild.
  - The evidence introduces three tiers by what survives a rebuild, and the claim restates that classification basis.
- **FAIL** In the Context Store's tiers, Derived content is entries and corpus chunked from an ingested document. — unfaithful
  - The evidence gives entries and corpus chunked from an ingested document as an example of Derived, while the claim presents that example as the identity of Derived content.
- **PASS** Derived content in the Context Store is reproducible: re-ingesting the ingested document reproduces it.
  - The evidence marks Derived as reproducible by re-ingesting the document, and the claim restates that mechanism.
- **FAIL** In the Context Store's tiers, Witnessed content is a claim extracted from a conversation or a directly typed assertion. — unfaithful
  - The evidence gives a claim from a conversation or a directly typed assertion as an example of Witnessed, while the claim presents that example as the identity of Witnessed content.
- **PASS** Witnessed content in the Context Store is not reproducible, because the moment happened once.
  - The evidence marks Witnessed as not reproducible because the moment happened once, and the claim restates both the property and its reason.
- **PASS** In the Context Store's tiers, Adjudicated content consists of judgements such as *this supersedes that*, *these two are the same*, *this source is unreliable*, and *this claim is wrong*.
  - The evidence lists the four adjudication judgements as examples, and the claim preserves them with 'such as'.
- **PASS** Adjudicated content in the Context Store is never reproducible, because it is human judgement.
  - The evidence marks Adjudicated as never reproducible because it is human judgement, and the claim restates both parts.
- **PASS** Derived content in the Context Store is cheap.
  - The evidence states Derived content is cheap, and the claim restates it directly.
- **PASS** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence lists chunking improvement, extraction change, and contaminating bad ingest as the triggers for purging and rebuilding, and the claim preserves all three.
- **PASS** Derived content in the Context Store can be purged and rebuilt freely.
  - The evidence says Derived content should be able to be purged and rebuilt freely, and the claim restates that free capability.
- **FAIL** Adjudications in the Context Store are the opposite of Derived content: they are not cheap and not rebuildable. — not atomic
  - The evidence calls adjudications the opposite of the preceding cheap and freely rebuildable Derived description, but the claim bundles the two distinct properties of not being cheap and not being rebuildable into one assertion.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence describes adjudications as the accumulated output of the neuromancer doing the one job nothing else can do, and the claim restates that description.
- **FAIL** Nothing regenerates adjudications in the Context Store. — wrong kind (should be Behaviour)
  - The evidence states nothing regenerates adjudications, but the claim is a factual regenerability property rather than a must or must-never rule.
- **FAIL** Storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence states storing adjudications with regenerable content risks destroying the only irreplaceable thing on purge, but the claim states that consequence rather than a must or must-never rule.
- **PASS** Adjudications live apart from regenerable content, in `context_adjudications`, outside the purge path.
  - The evidence places adjudications apart in context_adjudications outside the purge path, and the claim restates that single placement design.
- **FAIL** The `context_adjudications` table is append-only. — wrong kind (should be Design)
  - The evidence describes context_adjudications as append-only, but that is a table design property rather than a must or must-never rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild of the Context Store mints new `entry_id` values, so any judgement referencing an old `entry_id` dangles.
  - The evidence states that a purge-and-rebuild mints new entry_id values so a judgement referencing one dangles, and the claim restates that causal behaviour with the Context Store context.
- **PASS** In the Context Store's adjudication record, adjudications anchor on content hash plus source path plus section path, not on `entry_id`.
  - The evidence and section heading show adjudications anchor on content hash plus source path plus section path rather than entry_id, and the claim states exactly that anchoring design.
- **PASS** Adjudications anchor on content hash plus source path plus section path because that identity is one a rebuild reproduces when the underlying material is unchanged.
  - The evidence presents the three-part identity as one a rebuild reproduces when the underlying material is unchanged, and the claim states that reproducibility as the reason for anchoring on it.
- **PASS** In the Context Store's adjudication record, when the material has changed the adjudication's anchor fails to resolve, loudly.
  - The evidence states that when the material has changed the anchor fails to resolve loudly, and the claim restates that conditional behaviour without strengthening it.
- **PASS** In the Context Store's adjudication record, an anchor that fails to resolve loudly because the material has changed is treated as correct rather than unfortunate.
  - In section context the evidence's "That" refers to loud anchor failure when the material has changed and calls it correct rather than unfortunate, and the claim spells out that evaluation as the chosen alternative.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence states a judgement does not automatically transfer to a rewritten paragraph and gives the modal reasons that the rewrite may have fixed the issue or introduced something new, and the claim preserves both the rule and its reasons.
- **PASS** In the Context Store's adjudication record, a dangling adjudication becomes a queue item reading "this judgement has lost its target, re-examine it", which is the honest outcome.
  - The evidence states a dangling adjudication becomes a queue item with that wording as the honest outcome, and the claim restates that handling and characterization.
- **FAIL** In the Context Store's adjudication record, a dangling adjudication is never silently re-applied, because silently re-applying it would be fabrication. — unfaithful
  - The evidence says silently re-applying would be fabrication, but the claim strengthens that conditional condemnation into an absolute "never" prohibition that the text does not state.
- **FAIL** In the Context Store's adjudication record, a dangling adjudication is never silently dropped, because silently dropping it would be loss. — unfaithful
  - The evidence says silently dropping would be loss, but the claim strengthens that conditional condemnation into an absolute "never" prohibition that the text does not state.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **PASS** Tier 1 enforcement, making a violation structurally impossible, is cheaper and stronger than any check.
  - The heading and quoted line present Tier 1 structural impossibility as cheaper and stronger than any check, and the claim asserts exactly that comparison, so it is sound.
- **PASS** The examples of Tier 1 enforcement follow directly from the laws.
  - The quoted line presents the following items as examples that follow directly from the laws, and the claim asserts the same provenance for Tier 1 examples, so it is sound.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The evidence states that IContextRepo exposes no delete outside the GDPR cascade, and the claim asserts the same interface limitation, so it is sound.
- **PASS** The First Law cannot be violated through the repository because IContextRepo has no method that deletes.
  - The evidence states the First Law cannot be violated through the repository because no method does it, and the claim asserts that prohibition with the repository deletion reason, so it is sound.
- **PASS** Recall returns a RecallResult, never a bare IReadOnlyList<ContextEntry>.
  - The evidence states Recall returns RecallResult and never a bare IReadOnlyList<ContextEntry>, and the claim asserts the same return-type restriction, so it is sound.
- **PASS** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about.
  - The evidence states entries cannot be obtained without OmittedForBudget and the deficit flags because the disclosure is attached to what it discloses about, and the claim asserts that restriction with its reason, so it is sound.
- **FAIL** The disclosure comes attached to the thing it discloses about. — not standalone, wrong kind (should be Design)
  - The evidence gives the attachment phrase as part of the RecallResult design, but the claim presents it as a standalone definition using the ambiguous pronoun-based wording 'the disclosure' and 'it', so its kind and standalone form are unsound.
- **PASS** Scoring returns an ActivationTrace, never a bare double.
  - The evidence states Scoring returns ActivationTrace and never a bare double, and the claim asserts the same return-type restriction, so it is sound.
- **FAIL** An unexplainable ranking is not representable. — wrong kind (should be Design)
  - The evidence states an unexplainable ranking is not representable, but the claim presents a structural design consequence as a time-bound status, so its kind is unsound.
- **PASS** ContextLineage is init-only.
  - The evidence states ContextLineage is init-only, and the claim asserts the same type property, so it is sound.
- **FAIL** Append-only is a property of the ContextLineage type, not a convention. — wrong kind (should be Design)
  - The evidence states append-only is a property of the type rather than a convention, but the claim presents that structural design classification as a rule, so its kind is unsound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Suppressions are claims

- **FAIL** Under the Context Store's laws, a linter that cannot be suppressed gets disabled wholesale, which is worse than not having the linter at all. — wrong kind (should be Behaviour)
  - The evidence states an unsuppressible linter gets disabled wholesale and is worse than none, and the claim restates that consequence without adding a prescription, so it is sound as a behavioural description.
- **FAIL** Under the Context Store's laws, a linter that can be suppressed only with a written justification turns every suppression into an artifact. — wrong kind (should be Behaviour)
  - The evidence states suppressibility only with a written justification turns suppressions into artifacts, and the claim restates that effect, so it is sound as a description of what the linter does.
- **PASS** In the Context Store's laws, a suppression is allowed only with a written justification.
  - The evidence states suppression is possible only with a written justification, and the claim restates that restriction as a may-only rule, so it is sound.
- **PASS** The pragma comment carrying a justification is a claim about why a Context Store law was set aside.
  - The evidence calls the justification comment a claim about why a law was set aside, and the claim defines the pragma comment in those terms, so it is sound.
- **FAIL** A suppression's justification comment is attributed by `git blame`, preserved in history, and contestable in review. — not atomic
  - The evidence lists git blame attribution, preservation in history, and contestability in review, and the claim bundles all three properties into one assertion, so it is supported but not atomic.
- **PASS** Under the Context Store's laws, suppressions are subject to the same treatment as everything else in the store.
  - The evidence states suppressions are subject to the same treatment as everything else in the store, and the claim restates that governing requirement, so it is sound.
- **PASS** The recurring move in the Context Store's enforcement is to not try to prevent the thing but to make the thing leave a mark.
  - The evidence identifies the recurring move as not preventing the thing but making it leave a mark, and the claim restates that choice between prevention and marking, so it is sound.
- **PASS** Today none of the suppression-as-claim mechanism under the Context Store's laws is built.
  - The evidence states none of this is built, and the claim restates that present unbuilt status for the suppression-as-claim mechanism, so it is sound.
- **PASS** The unbuilt suppression mechanism under the Context Store's laws is all ordinary Roslyn work.
  - The evidence states all of it is ordinary Roslyn work, and the claim restates that implementation character for the unbuilt mechanism, so it is sound.
- **PASS** Making suppressions leave a mark is described as the most direct way to stop the Context Store's laws from being a document nobody reads.
  - The evidence calls building it the most direct way to stop these laws being a document nobody reads, and the claim restates that purpose for making suppressions leave a mark, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** The Context Store's threat model is explicit about which parties are currently hard to tamper with because the answer is changing.
  - The opening sentence says it is worth being explicit about which parties are currently hard to tamper with because the answer is changing, and the claim restates that framing for the Context Store.
- **PASS** Today, in the Context Store, the reasoner is a partial check.
  - The evidence directly states that today the reasoner is a partial check, and the claim adds only the Context Store context.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence states that a hosted frontier model is a party the operator cannot silently modify, and the claim preserves that property without strengthening it.
- **PASS** If the Context Store is captured but the model is not, the model can notice — decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence states that if the store is captured but the model is not, the model can decline unsupported assertions or flag one-sidedness, and the claim preserves that condition and both responses.
- **FAIL** A model that is not captured provides a genuine, if accidental, separation of powers over the captured Context Store. — wrong kind (should be Behaviour)
  - The preceding scenario of a captured store with an uncaptured model noticing explains the quoted separation of powers, and the claim resolves that reference while keeping the genuine, if accidental, qualifier.
- **PASS** In the Context Store, the reasoner's status as a partial check is temporary.
  - The quoted 'It is temporary' refers in the section to the reasoner being a partial check, and the claim resolves that reference without adding a condition.
- **PASS** Local models are already viable as the reasoner for the Context Store and will only get easier to run well.
  - The evidence states that local models are already viable here and will only get easier to run well, and the claim restates that present and future viability for the Context Store.
- **PASS** LM Studio is the default provider for the Context Store's model.
  - The evidence gives LM Studio in parentheses as the default provider, and the claim identifies it as the default provider for the Context Store model.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence states that a locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command, and the claim preserves those methods and that capability.
- **PASS** Once a locally-run model can be edited to confabulate, the operator controls both the record and the reasoner and the separation of powers is gone.
  - The evidence states that at that point the operator controls both the record and the reasoner and the separation is gone, and the claim preserves that consequence and its condition.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The evidence directly states that no safeguard may depend on model behaviour, and the claim preserves that prohibition with Context Store context.
- **FAIL** In the Context Store, enforcement that leans on "the LLM will notice" evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence describes enforcement leaning on the model as evaporating exactly when needed, which is what that enforcement does rather than a must or must-not prescription, and the claim preserves the timing.
- **PASS** The fact that enforcement leaning on the model evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The evidence calls the evaporation point the strongest argument for keeping the Four Laws mechanical and in the data layer, and the claim preserves that argument and prescription while omitting the separate Law Zero part.
- **FAIL** Law Zero is meant to be a correspondence property rather than a judgement the model is asked to make. — wrong kind (should be Decision)
  - The evidence presents Law Zero as a correspondence property rather than a judgement the model is asked to make, a choice between alternatives, and the claim preserves that contrast and the meant-to-be qualifier.
- **PASS** The durable defence in the Context Store is tamper-evidence, not incorruptibility.
  - The evidence directly states that the durable defence is tamper-evidence, not incorruptibility, and the claim preserves that choice between alternatives.
- **PASS** Two tamper-evidence mechanisms are named for the Context Store and neither is built.
  - The evidence introducing the tamper-evidence mechanisms states there are two mechanisms and neither is built, and the claim preserves both the count and the unbuilt status.
- **PASS** The first tamper-evidence mechanism named for the Context Store is hash-chained lineage.
  - The first bullet names hash-chained lineage, and the claim identifies it in list order as the first tamper-evidence mechanism for the Context Store.
- **PASS** In hash-chained lineage, each `context_lineage` row carries a hash of its predecessor.
  - The evidence states that each context_lineage row carries a hash of its predecessor, and the claim preserves that structure exactly.
- **PASS** With hash-chained lineage, retroactive edits stop being silent, because the chain breaks.
  - The evidence states that retroactive edits stop being silent because the chain breaks, and the claim preserves both the effect and its reason.
- **PASS** Under hash-chained lineage an operator can still change the audit, but not invisibly.
  - The evidence under hash-chained lineage states that an operator can still change the audit but not invisibly, and the claim preserves the still qualifier and that contrast.
- **PASS** The second tamper-evidence mechanism named for the Context Store is model identity as provenance.
  - The second bullet names model identity as provenance, and the claim identifies it in list order as the second tamper-evidence mechanism for the Context Store.
- **PASS** `AuthorKind.Agent` should record which model and which version asserted a claim, not merely "an agent".
  - The evidence states that AuthorKind.Agent should record which model and which version asserted a claim rather than merely an agent, and the claim preserves that intended recording.
- **PASS** With model identity as provenance, a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together.
  - The evidence states that a model swap or fine-tune becomes a visible discontinuity and earlier and later assertions stay distinguishable rather than blending, and the claim preserves that effect.
- **PASS** Hash-chained lineage and model identity as provenance are both cheap additions to `context_lineage`.
  - The evidence states that both mechanisms are cheap additions to context_lineage, and the claim preserves that cost and location for both named mechanisms.
- **PASS** `context_lineage` is already append-only.
  - The evidence states that context_lineage is already append-only, and the claim preserves that current property.
- **FAIL** Neither hash-chained lineage nor model identity as provenance prevents capture; both make capture legible afterwards. — wrong kind (should be Behaviour)
  - The evidence states that neither mechanism prevents capture but both make capture legible afterwards, describing their effects rather than a current status, and the claim preserves the contrast.
- **PASS** Making capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence identifies making capture legible afterwards as the only category of defence that survives the operator being the adversary, and the claim preserves that only qualifier and category selection.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** In Continuum Engine's Context Store laws, where two laws conflict, the law with the lower number wins.
  - The evidence states that where two laws conflict the lower number wins, and the claim faithfully restates that precedence for the Context Store laws.
- **FAIL** In Continuum Engine, the precedence rule that the lower-numbered law wins handles only the ordering of conflicting laws. — wrong kind (should be Behaviour)
  - The evidence states that the precedence handles ordering and the claim describes its limited scope, which is a behaviour of the rule rather than its design.
- **FAIL** The Context Store's precedence rule does not handle cases where every available option violates something and refusing to choose is itself a choice with consequences. — wrong kind (should be Behaviour)
  - The evidence states that the precedence does not handle cases where every option violates something and refusing to choose is itself a choice, and the claim restates that limitation as a description of what the rule does.
- **PASS** Restraint-only ethics have nothing to say about cases where every available option violates something and refusing to choose is itself a choice with consequences.
  - The evidence states that restraint-only ethics have nothing to say there, and the claim expands there to the harder-shape cases defined in the section.
- **PASS** The "Do no harm" principle assumes that a null action exists.
  - The evidence states that the Do no harm principle assumes a null action exists, and the claim faithfully restates that assumption as a definition.
- **PASS** The trolley problem is the standing counterexample to the assumption that a null action exists.
  - The evidence calls the trolley problem the standing counterexample in the context of the null-action assumption, and the claim faithfully states that definitional role.
- **PASS** Continuum Engine has genuine trolley cases, not hypotheticals, on paths that execute on every request.
  - The evidence states that this system has genuine trolley cases rather than hypotheticals on paths executing on every request, and the claim faithfully restates that present status.
- **PASS** In the Context Store's trolley cases, the lever for the Context budget case is that including entry A means excluding entry B.
  - The evidence table gives including entry A means excluding entry B as the Context budget lever, and the claim faithfully restates it.
- **PASS** In the Context Store's Context budget case there is no null action, because injecting nothing is also a choice, and usually the worse one.
  - The evidence table states injecting nothing is also a choice and usually the worse one for the Context budget case, and the claim faithfully gives that reason for no null action.
- **PASS** In the Context Store's trolley cases, the lever for the Retention window case is that pruning old reference events destroys record.
  - The evidence table gives pruning old reference events destroys record as the Retention window lever, and the claim faithfully restates it.
- **PASS** In the Context Store's Retention window case there is no null action, because unbounded growth makes the store unusable, which loses everything.
  - The evidence table states unbounded growth makes the store unusable and loses everything for the Retention window case, and the claim faithfully gives that reason for no null action.
- **PASS** In the Context Store's trolley cases, the lever for the Erasure request case is that honouring the request destroys the record.
  - The evidence table gives honouring the erasure request destroys the record as the Erasure request lever, and the claim faithfully restates it.
- **PASS** In the Context Store's Erasure request case there is no null action, because refusing the request harms the person, and retaining by default is a decision, not neutrality.
  - The evidence table states refusing harms the person and retaining by default is a decision rather than neutrality for the Erasure request case, and the claim faithfully gives those reasons for no null action.
- **PASS** In the Context Store's trolley cases, the lever for the Contested claim under budget case is that surfacing one side may be worse than surfacing neither.
  - The evidence table gives surfacing one side may be worse than surfacing neither as the Contested claim lever, and the claim faithfully preserves the may qualifier.
- **PASS** In the Context Store's Contested claim under budget case there is no null action, because omitting both sides also removes the disagreement from view.
  - The evidence table states omitting both also removes the disagreement from view for the Contested claim case, and the claim faithfully gives that reason for no null action.
- **PASS** In the Context Store's trolley cases, the lever for the Retrieval noise (`ε`) case is accepting occasional retrieval failure.
  - The evidence table gives accepting occasional retrieval failure as the Retrieval noise lever, and the claim faithfully restates it.
- **PASS** In the Context Store's Retrieval noise (`ε`) case there is no null action, because determinism entrenches the ranking's own bias, as RECALL_AND_ACTIVATION §10 states.
  - The evidence table states determinism entrenches the ranking's own bias with the RECALL_AND_ACTIVATION section 10 citation for the Retrieval noise case, and the claim faithfully gives that reason for no null action.
- **PASS** In Continuum Engine, assembly is structurally a trolley problem.
  - The evidence states assembly is structurally a trolley problem, and the claim faithfully restates that structural characterization.
- **PASS** In Continuum Engine, every context is a decision about what to omit.
  - The evidence states every context is a decision about what to omit, and the claim faithfully restates how assembly works.
- **PASS** The Second Law of the Context Store exists to prevent omission, which is the exact harm assembly's decision about what to omit causes.
  - The evidence states omission is the exact harm the Second Law exists to prevent following the decision about what to omit, and the claim faithfully restates that purpose.
- **PASS** The Context Store's laws are in tension with the operational reality of the system on every single request.
  - The evidence states the laws are in tension with operational reality on every single request, and the claim faithfully restates that current status.
- **FAIL** Pretending that the Context Store's laws are not in tension with operational reality would make those laws decorative. — wrong kind (should be Behaviour)
  - The evidence states pretending otherwise would make them decorative, and the claim expands otherwise to denying the tension as a consequence rather than a prescribing rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **PASS** The resolution rule of Precedence has three steps, and they apply in order.
  - The evidence states three steps in order and the claim restates that the resolution rule has three ordered steps, so it is sound.
- **PASS** In the resolution rule of Precedence, the three ordered steps replace "do no harm" where harm is forced.
  - The evidence says this replaces do no harm where harm is forced and the claim attributes that replacement to the three ordered steps, so it is sound.
- **PASS** Step 1 of the resolution rule of Precedence is to prefer the reversible harm.
  - The evidence heads step 1 as preferring the reversible harm and the claim restates it as step 1, so it is sound.
- **PASS** Omitting an entry from one context is reversible because the next turn can include the entry.
  - The evidence says omitting an entry from one context is reversible because the next turn can include it and the claim restates that reason, so it is sound.
- **PASS** Deleting a row is not reversible.
  - The evidence continues that deleting a row is not, after stating omitting is reversible, and the claim restates that deleting a row is not reversible, so it is sound.
- **PASS** Pruning an event is not reversible.
  - The evidence continues that pruning an event is not, after stating omitting is reversible, and the claim restates that pruning an event is not reversible, so it is sound.
- **PASS** Where the choice is between a loss that can be undone and one that cannot, the reversible loss must be taken, even when it is larger in the moment.
  - The evidence instructs taking the reversible loss even when larger in the moment and the claim restates that instruction as a must, so it is sound.
- **PASS** The principle of preferring the reversible harm is already load-bearing elsewhere in the design.
  - The evidence says this principle is already load-bearing elsewhere in the design and the claim restates that status, so it is sound.
- **PASS** In the design, decay is a view rather than a write.
  - The evidence gives decay as a view rather than a write and the claim restates that design fact, so it is sound.
- **PASS** In the design, supersession appends rather than deletes.
  - The evidence gives supersession as appending rather than deleting and the claim restates that design fact, so it is sound.
- **PASS** Precedence makes the principle of preferring the reversible harm explicit as the tiebreaker.
  - The evidence says Precedence just makes it explicit as the tiebreaker and the claim identifies it as the reversible-harm principle, so it is sound.
- **PASS** Step 2 of the resolution rule of Precedence is to make the choice visible and never to omit silently.
  - The evidence heads step 2 with making the choice visible and never omitting silently and the claim restates both, so it is sound.
- **PASS** The system cannot decide which side of a trolley case is better.
  - The evidence says the system cannot decide which side of a trolley case is better and the claim restates that limitation, so it is sound.
- **PASS** The system can refuse to hide that it pulled the lever.
  - The evidence says it can refuse to hide that it pulled the lever and the claim restates that capability for the system, so it is sound.
- **PASS** An assembly that omits must say so, reporting how many candidates cleared threshold, how many were included, and on what ordering.
  - The evidence says an assembly that omits must say so with the threshold, inclusion, and ordering counts and the claim restates those required reports, so it is sound.
- **PASS** A pruning pass must record what the pruning pass pruned.
  - The evidence says a pruning pass must record what it pruned and the claim restates that requirement, so it is sound.
- **PASS** The step-2 requirement to make the choice visible is Law Zero as a correspondence property doing its actual work.
  - The evidence introduces Law Zero as a correspondence property doing its actual work in the step-2 context and the claim restates that identification, so it is sound.
- **PASS** If something was lost, representing the result as complete is a misrepresentation of what is held.
  - The evidence says representing a loss as complete is a misrepresentation of what is held and the claim restates that conditional principle, so it is sound.
- **PASS** Step 3 of the resolution rule of Precedence is that where the harm is irreversible and forced, the system escalates rather than decides.
  - The evidence heads step 3 with escalating rather than deciding when harm is irreversible and forced and the claim restates that step, so it is sound.
- **PASS** The system does not get to make an unrecoverable choice unilaterally.
  - The evidence says the system does not get to make an unrecoverable choice unilaterally and the claim restates that prohibition, so it is sound.
- **PASS** The system gets to demand an unrecoverable decision from explicit configured policy, or from the neuromancer.
  - The evidence says the system gets to demand one from explicit configured policy or the neuromancer and the claim identifies one as the unrecoverable decision, so it is sound.
- **PASS** An irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The evidence calls a silent heuristic irreversible decision the worst outcome because it is unrecoverable and unattributed and the claim restates both the ranking and its reason, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, if something does not work end to end, it is not finished.
  - The quoted heading states the rule verbatim and the claim reproduces it without addition, so it is sound.
- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the rule that if something does not work end to end it is not finished.
  - The evidence says every Definition of Done ends with this item, referring to the heading rule, and the claim expands that reference without adding content, so it is sound.
- **PASS** In Continuum Engine, no other item substitutes for the end-to-end item in a Definition of Done.
  - The evidence expressly says no other item substitutes for this item, so the claim is sound.
- **PASS** In Continuum Engine, a change is not done merely because it is built, compiles, or its tests pass.
  - The evidence lists built, compiles, and tests pass as not done, and the claim captures that single insufficiency rule, so it is sound.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done by exercise on the real path and inspected correct result, and the claim reproduces that definition, so it is sound.
- **PASS** In Continuum Engine, every plan's last step is the proof of the change.
  - The evidence says every plan's last step is the proof, and the claim adds only the contextual object of the proof, so it is sound.
- **PASS** In Continuum Engine, the plan's proof is carried out by launching the change as the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The evidence gives the two alternative proof actions, launching the AppHost or Console command or running real-path integration tests, and the claim reproduces them, so it is sound.
- **PASS** In Continuum Engine, the result of the proof must be shown.
  - The evidence imperatively says then show the result, and the claim renders that as a requirement to show the proof result, so it is sound.
- **PASS** In Continuum Engine, once a change is proven, it must be closed out.
  - The evidence places Then close it out after the proof step, and the claim captures that required closing-out sequence, so it is sound.
- **PASS** When closing out a change in Continuum Engine, the documentation the change affects must be updated, including each touched project's `README.md`.
  - The evidence requires updating affected documentation including each touched project's README.md, and the claim reproduces that requirement, so it is sound.
- **PASS** When closing out a change in Continuum Engine, `docs/arch/FINDINGS.md` must be updated with what is complete.
  - The evidence requires updating docs/arch/FINDINGS.md with what is complete, and the claim reproduces that requirement, so it is sound.
- **PASS** When closing out a feature in Continuum Engine, the feature's journal entry must be updated.
  - The evidence lists updating the feature's journal entry under close it out, and the claim reproduces that requirement, so it is sound.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The evidence states there is one entry per feature per day, and the claim reproduces that statement, so it is sound.
- **FAIL** In Continuum Engine, the journal entries are in `docs/journal/JOURNAL.md`. — unsupported, unfaithful
  - The evidence says see docs/journal/JOURNAL.md after stating the frequency, but it does not state that journal entries are in that file, so the claim adds an unsupported location.
- **PASS** In Continuum Engine, performance must be measured rather than assumed, a rule added on 2026-09-25.
  - The evidence heads the section Measured, not assumed and dates it 2026-09-25, and the claim reproduces that measured-over-assumed rule with its date, so it is sound.
- **PASS** In Continuum Engine, a core critical feature has a BenchmarkDotNet benchmark of its functions.
  - The evidence states a core critical feature has a BenchmarkDotNet benchmark of its functions, and the claim reproduces that requirement, so it is sound.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark that runs from the Console.
  - The evidence states a BenchmarkDotNet-complex flow has an end-to-end benchmark run from the Console, and the claim reproduces that requirement, so it is sound.
- **PASS** In Continuum Engine, all benchmark code lives in one project, `src/Core/Utilities/Continuum.Benchmarks`.
  - The evidence states all benchmark code lives in one named project, and the claim reproduces that placement rule, so it is sound.
- **PASS** In Continuum Engine, the Console only parses, composes and prints.
  - The evidence states the Console only parses, composes, and prints, and the claim reproduces that restriction, so it is sound.
- **PASS** In Continuum Engine, benchmark results are checked in — `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark — so they can't be lost again.
  - The evidence states results are checked in at the named locations so they cannot be lost again, and the claim reproduces both the rule and its reason, so it is sound.
- **PASS** In Continuum Engine, benchmark results are checked in as `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark.
  - The evidence states results are checked in at the named locations, and the claim reproduces those locations while omitting only the reason, so it is sound.
- **PASS** In Continuum Engine, a benchmark run's files go to `docs/benchmarks/<benchmark>/<runtime>/`, for example `durable-inference/vllm/`.
  - The evidence gives the docs/benchmarks/<benchmark>/<runtime>/ destination and the durable-inference/vllm example, and the claim reproduces them, so it is sound.
- **PASS** In Continuum Engine, a benchmark run's raw data is moved to `../thread-unsafe` for analysis.
  - The evidence states raw data is moved to ../thread-unsafe for analysis, and the claim reproduces that requirement, so it is sound.
- **PASS** In Continuum Engine, each benchmark's `RESULTS.md`, summary and note stays in `docs/benchmarks`.
  - The evidence says each RESULTS.md, summary, and note stays here in the docs/benchmarks tree, and the claim states that broader location without adding stronger content, so it is sound.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence states a benchmark may be deferred when the user asks, and the claim reproduces that permission and condition, so it is sound.
- **PASS** In Continuum Engine, a missing benchmark goes into `docs/arch/FINDINGS.md`, so it is never silently skipped.
  - The evidence states a missing benchmark goes into docs/arch/FINDINGS.md so it is never silently skipped, and the claim reproduces both the rule and its reason, so it is sound.
- **PASS** In Continuum Engine, a benchmark study follows `docs/benchmarks/BRIEF.md`.
  - The evidence states a benchmark study follows docs/benchmarks/BRIEF.md, and the claim reproduces that requirement, so it is sound.
- **FAIL** In a Continuum Engine benchmark study, settings must be matched and every difference written down before the first run. — not atomic
  - The evidence gives both matched settings and writing every difference down before the first run, but the claim bundles those two distinct requirements into one fact, so it is not atomic.
- **PASS** In a Continuum Engine benchmark study, every address is pinned to an IP.
  - The evidence lists every address pinned to an IP, and the claim reproduces that single requirement, so it is sound.
- **PASS** In a Continuum Engine benchmark study, each runtime is alone on the card.
  - The evidence lists each runtime alone on the card, and the claim reproduces that single requirement, so it is sound.
- **PASS** In a Continuum Engine benchmark study, loggers run throughout.
  - The evidence lists loggers running throughout, and the claim reproduces that single requirement, so it is sound.
- **PASS** In a Continuum Engine benchmark study, every run is kept.
  - The evidence lists every run kept, and the claim reproduces that single requirement, so it is sound.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in `LOCAL_LLM.md`.
  - The evidence states anything touching a model must pass the four conditions in LOCAL_LLM.md, and the claim reproduces that requirement, so it is sound.
- **PASS** In Continuum Engine, the four conditions for anything touching a model are preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence enumerates the four conditions as preflight and warmup passed, the real model, the request verified on the wire, and the output read, and the claim reproduces that enumeration, so it is sound.
- **PASS** In Continuum Engine, if something could not be run end to end, that must be said.
  - The evidence imperatively says say so when it could not be run end to end, and the claim renders that as a requirement to state the failure, so it is sound.
- **PASS** In Continuum Engine, something that could not be run end to end is reported as unfinished, stating what was not run, why, and what it would take.
  - The evidence in context requires reporting the unrun case as unfinished with what was not run, why, and what it would take, and the claim reproduces that requirement, so it is sound.
- **PASS** In Continuum Engine, "most of it" is never rounded up to "done".
  - The evidence says never round most of it up to done, and the claim reproduces that prohibition with its qualifier, so it is sound.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence states a component with no callers is not a working system, and the claim reproduces that statement, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** Under Continuum Engine's Layer Isolation rules, dependencies flow Hosts → Services → Repos/Clients → external libs.
  - The evidence states the dependency direction as Hosts → Services → Repos/Clients → external libs, and the claim asserts exactly that flow, so it is sound.
- **PASS** Under Continuum Engine's Layer Isolation rules, layers must never be skipped.
  - The evidence says no layer skipping, and the claim restates that as layers must never be skipped, so it is sound.
- **PASS** Repo types, the records from Core/Repos/, never leak past the service layer.
  - The evidence says repo types from Core/Repos/ never leak past the service layer, and the claim asserts the same prohibition, so it is sound.
- **PASS** In Continuum Engine, services consume repo types internally but return their own DTOs when the shape diverges.
  - The evidence says services consume repo types internally but return their own DTOs when the shape diverges, and the claim asserts the same conditional behaviour, so it is sound.
- **PASS** When repo and service shapes are identical early on, services may return repo types temporarily.
  - The evidence allows services to return repo types temporarily when shapes are identical early on, and the claim asserts that same permission with the same qualifiers, so it is sound.
- **PASS** The host must never expose repo types, even when services return repo types temporarily because shapes are identical early on.
  - The evidence adds that the host must never expose repo types in that temporary case, and the claim asserts that prohibition with the same condition, so it is sound.
- **PASS** Service types, the records from Core/Services/, are the domain model.
  - The evidence defines service types from Core/Services/ as the domain model, and the claim gives the same definition, so it is sound.
- **PASS** Hosts consume service types, the records from Core/Services/ that form the domain model.
  - The evidence says hosts consume these service types, and the claim asserts hosts consume the Core/Services/ records that form the domain model, so it is sound.
- **PASS** Client types, the DTOs from Core/Clients/, are the API contract.
  - The evidence defines client types from Core/Clients/ as the API contract, and the claim gives the same definition, so it is sound.
- **PASS** Hosts reference client projects and return client DTOs from route handlers.
  - The evidence says hosts reference client projects and return client DTOs from route handlers, and the claim asserts both parts exactly, so it is sound.
- **PASS** The host is the mapping layer, mapping service types to client DTOs.
  - The evidence identifies the host as the mapping layer from service types to client DTOs, and the claim asserts the same mapping role, so it is sound.
- **PASS** Hosts depend on Clients for shared request/response contracts.
  - The evidence says hosts depend on Clients for shared request/response contracts, and the claim asserts the same dependency, so it is sound.
- **PASS** The API and its typed HTTP client use the exact same types.
  - The evidence says the API and its typed HTTP client use the exact same types, and the claim asserts the same shared-type statement, so it is sound.
- **PASS** In Continuum Engine, the host must contain no duplicate DTOs.
  - The evidence says there are no duplicate DTOs in the host, and the claim restates that as a prohibition on duplicate DTOs, so it is sound.
- **PASS** Enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums.
  - The evidence places enums in an Enums.cs file in the owning project, typically Core/Repos/ for domain enums, and the claim asserts the same location with the same typical qualifier, so it is sound.
- **PASS** Domain enums typically live in the Enums.cs file in Core/Repos/.
  - The evidence gives Core/Repos/ as the typical location for domain enums in Enums.cs, and the claim asserts that typical location without dropping the qualifier, so it is sound.
- **PASS** Higher layers reference enums via project dependency.
  - The evidence says higher layers reference enums via project dependency, and the claim asserts the same reference mechanism, so it is sound.
- **PASS** Route handlers in Hosts/ map between layers.
  - The evidence states route handlers in Hosts/ map between layers, and the claim asserts the same mapping responsibility, so it is sound.
- **PASS** Services never reference client DTOs.
  - The evidence says services never reference client DTOs, and the claim asserts the same prohibition, so it is sound.
- **PASS** Clients never reference repo types.
  - The evidence says clients never reference repo types, and the claim asserts the same prohibition, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** Continuum Engine targets .NET 10 / C# 14.0.
  - The evidence states the .NET 10 and C# 14.0 target and the claim restates that target only.
- **PASS** In Continuum Engine, code never targets older frameworks than .NET 10 / C# 14.0.
  - The evidence says do not target older frameworks than the stated versions and the claim restates that prohibition.
- **PASS** In Continuum Engine, only Dapper and Npgsql may be used for data access.
  - The evidence restricts the stack to Dapper and Npgsql only and the claim restates that restriction for data access.
- **PASS** In Continuum Engine, all SQL is parameterized, co-located, and never concatenated.
  - The evidence lists parameterized, co-located and never concatenated SQL and the claim restates all three properties.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - The evidence directs schema and seed changes to edit the original init script at the stated CREATE or row locations.
- **PASS** In Continuum Engine, an update script is never added for a schema or seed change.
  - In the schema-change context the evidence says never add an update script and the claim restates that prohibition.
- **PASS** An existing database doesn't re-run an edited init script because DbUp journals scripts by name.
  - The evidence explains that DbUp journals scripts by name so an existing database does not re-run an edited script.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script, as described in `Continuum.AppHost/README.md`.
  - The evidence says to rebuild the dev database to apply an edited script and points to the stated README.
- **PASS** The Continuum Engine dev database's data is disposable, and is dropped after extraction tests anyway.
  - The evidence states that the dev database data is disposable and is dropped after extraction tests.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence requires the init scripts alone to always build the current database.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - The evidence states that existing update scripts get folded in and deleted and the claim restates that outcome.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence states that Temporal workflows are deterministic and the claim restates that requirement.
- **PASS** In Continuum Engine, non-determinism occurs only inside Activities.
  - The evidence states that non-determinism occurs only inside Activities and the claim restates that restriction.
- **PASS** In Continuum Engine, a client never sees a Redis key.
  - The evidence states that clients never see Redis keys and the claim restates that prohibition.
- **PASS** In Continuum Engine, clients receive only Gateway URLs and attach tokens.
  - The evidence limits what clients see to Gateway URLs and attach tokens and the claim restates that limit.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence states that Gateways never call inference providers and the claim restates that prohibition.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence states that only Workers execute inference and the claim restates that restriction.
- **PASS** In Continuum Engine, Span-based CommunityToolkit overloads are preferred.
  - The evidence says to prefer Span-based CommunityToolkit overloads and the claim restates that preference.
- **FAIL** In Continuum Engine, CommunityToolkit use is zero-copy, with no intermediate byte arrays. — wrong kind (should be Design)
  - The evidence describes Span-based use as zero-copy with no intermediate byte arrays and the claim restates that design property rather than an imperative.
- **PASS** In Continuum Engine, new code that touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching must have a BenchmarkDotNet benchmark written for it.
  - The evidence requires a BenchmarkDotNet benchmark for new code touching hot paths or allocation-sensitive areas such as the listed examples.
- **FAIL** In Continuum Engine, a BenchmarkDotNet benchmark comparing candidate approaches is written in `src/Core/Utilities/Continuum.Benchmarks`. — unfaithful, not standalone
  - The evidence gives the benchmark location and comparison only for hot-path benchmarks while the claim drops that condition and states the location unconditionally.
- **PASS** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` move into `src/Core/Utilities/Continuum.Benchmarks` as they are touched.
  - The evidence says the older benchmark suites move to the stated location as they are touched and the claim restates that future migration.
- **PASS** In Continuum Engine, benchmarks use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - The evidence says to use MemoryDiagnoser and ShortRunJob to measure allocations empirically and the claim restates that measurement setup.
- **PASS** In Continuum Engine, the benchmark is committed alongside the code so that the decision is reproducible.
  - The evidence says to commit the benchmark alongside the code so the decision is reproducible and the claim restates the rule and its reason.
- **PASS** In Continuum Engine, gut feel is not evidence; numbers are.
  - The evidence states that gut feel is not evidence and numbers are and the claim restates that standard.
- **PASS** A parameter is never fitted on a metric that a weaker setting improves for free, because recall rises monotonically as a retrieval threshold falls, so fitting on recall alone drives the threshold until the gate stops firing.
  - The evidence prohibits fitting on a metric a weaker setting improves for free and gives the recall threshold and gate mechanism as the reason.
- **PASS** Fitting on recall alone drives the retrieval threshold until the gate stops firing, and the headline number improves while the mechanism beneath it dies.
  - The evidence states that fitting on recall alone drives the threshold until the gate stops firing while the headline improves and the mechanism dies.
- **PASS** In Continuum Engine, a parameter is fitted on a balanced objective of recall and correct abstention.
  - The evidence says to fit on a balanced objective of recall and correct abstention and the claim restates that requirement.
- **PASS** Where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence says to apply an invariant as an admissibility filter over the parameter grid rather than judging cells by eye.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence gives the date and states the top-scoring configuration was rejected for failing cold-start reachability and the claim restates that rejection.
- **FAIL** The configuration rejected on 2026-09-21 would have been judged wrong as a judgement call. — unsupported, unfaithful, wrong kind (should be Decision)
  - The evidence attaches being judged wrong to the rejection as a judgement call rather than to the configuration itself and the claim reverses that subject.
- **PASS** In Continuum Engine, the primary source must be read and not summarised.
  - The evidence says to read the primary source and not summarise it and the claim restates that requirement.
- **FAIL** A search summary is not a citation. — wrong kind (should be Definition)
  - The evidence states that a search summary is not a citation and the claim restates that definition of what counts as a citation.
- **PASS** On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed.
  - The evidence states that four primary sources were worked from summaries on the stated date because no PDF text extractor was installed.
- **PASS** After `pdftotext -layout` was installed, the re-read of the four primary sources overturned five claims, three of which were about this codebase's own activation spec.
  - The evidence states that after pdftotext with layout was installed the re-read overturned five claims, three about the activation spec.
- **FAIL** In Continuum Engine, `pdftotext` is available and must be used to read papers. — not atomic
  - The evidence combines the status that pdftotext is available with the instruction to use it and the claim bundles those two assertions into one.
- **PASS** In Continuum Engine, a paper that is not already in `docs/research/` is fetched with `curl -sk`.
  - The evidence says to fetch a paper with curl using the stated flags when it is not already in the stated research directory.
- **PASS** When a source genuinely cannot be read, the claim is marked as secondary and the reason is said, so the recheck list already exists when access arrives.
  - The evidence says to mark a claim secondary and give the reason when a source genuinely cannot be read so the recheck list exists for later access.
- **PASS** An example model's settings are never quoted as an architecture default.
  - The evidence says never to quote an example model setting as an architecture default and the claim restates that prohibition.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`.
  - The evidence lists the ACT-R tutorial model settings for the three stated parameters and the claim restates those values.
- **FAIL** The architecture defaults are `0.0`, `nil` and `1.0`. — not standalone
  - The evidence lists the architecture defaults in order but the claim omits the ACT-R subject and therefore cannot be read alone.
- **FAIL** Multiple secondary sources repeat the tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — not standalone
  - The evidence states that secondary sources repeat the tutorial numbers as canonical and the error propagates silently into fitted constants and the claim restates that behaviour without naming ACT-R.
- **PASS** Defaults come from the reference manual or the source, never from a worked example.
  - The evidence states that defaults come from the reference manual or the source and never from a worked example.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence states that an evaluation corpus may not contain documents describing the evaluation and the claim restates that prohibition.
- **PASS** Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the inflation is invisible.
  - The evidence states that the listed document types score as gold when the harness searches them and the inflation is invisible.
- **PASS** A results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - The evidence states that a results table in the stated directory overstated recall for an entire session and the claim restates that past fact.
- **FAIL** Hand-maintained exclusion lists do not work, because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - The evidence explains that hand-maintained exclusion lists fail because the contaminating document is always written after the list and the claim restates that failure mechanism.
- **FAIL** The rule is enforced in code: the run fails if any corpus section mentions an arm or probe identifier. — not standalone
  - The evidence says to enforce the rule in code by failing the run when a corpus section mentions an arm or probe identifier but the claim refers only vaguely to the rule.

**Missed**
- The rejection of the top-scoring configuration would have been judged wrong if left as a judgement call, not the configuration itself.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **PASS** In Continuum Engine's build infrastructure, `Directory.Build.props` centralizes TFM, nullable, implicit usings and `<Version>`.
  - The evidence says Directory.Build.props centralizes TFM, nullable, implicit usings and <Version>, and the claim asserts exactly that centralization.
- **PASS** In Continuum Engine, csproj files must not duplicate the TFM, nullable, implicit usings and `<Version>` settings centralized in `Directory.Build.props`.
  - The evidence in context forbids duplicating the centralized Directory.Build.props settings in csproj files, and the claim asserts that prohibition with those settings named.
- **PASS** In the Continuum Engine build, analyzers are errors, so the build has zero warnings.
  - The evidence states analyzers are errors and that the resulting build has zero warnings, and the claim asserts that same error status and zero-warning result.
- **PASS** The Continuum Engine build sets `AnalysisLevel latest-recommended`, `EnforceCodeStyleInBuild` and `TreatWarningsAsErrors`, so the build has zero warnings.
  - The evidence lists AnalysisLevel latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors with the zero-warning result, and the claim asserts those settings and result.
- **PASS** In Continuum Engine, code fixes what an analyzer rule flags.
  - The evidence instructs fixing what a rule flags, and the claim asserts that fixing requirement in Continuum Engine.
- **PASS** In Continuum Engine, where a rule is wrong for one site, the rule is suppressed at that site with a justification, using `[SuppressMessage(..., Justification = ...)]` or a scoped `#pragma`.
  - The evidence prescribes site-local suppression with justification using SuppressMessage or a scoped pragma, and the claim asserts that same site-local method.
- **PASS** In Continuum Engine, only a rule wrong for the whole repo goes in `.editorconfig`, and it goes there with a comment.
  - The evidence limits editorconfig suppression to whole-repo rules and requires a comment, and the claim asserts both the limit and the comment.
- **PASS** In Continuum Engine, tests pass `TestContext.Current.CancellationToken` (xUnit1051).
  - The evidence states tests pass TestContext.Current.CancellationToken for xUnit1051, and the claim asserts that same test requirement.
- **PASS** In Continuum Engine, `Directory.Packages.props` provides central package management.
  - The evidence describes Directory.Packages.props as central package management, and the claim asserts that central package-management role.
- **PASS** In Continuum Engine, all NuGet package versions live in `Directory.Packages.props`.
  - The evidence in context says all NuGet versions live in Directory.Packages.props, and the claim asserts that same location for all NuGet versions.
- **PASS** In Continuum Engine, `Test.Build.props` is auto-imported for `*.Test`, `*.Tests` and `*.Testing` projects.
  - The evidence says Test.Build.props is auto-imported for *.Test, *.Tests and *.Testing, and the claim asserts that same auto-import scope.
- **PASS** In Continuum Engine, `Test.Build.props` provides `xunit.v3`, NSubstitute, coverlet, `OutputType=Exe`, and `global using Xunit`.
  - The evidence lists xunit.v3, NSubstitute, coverlet, OutputType=Exe and global using Xunit as provided by Test.Build.props, and the claim asserts that same list.
- **PASS** In Continuum Engine, a test csproj must not manually add the packages and settings that `Test.Build.props` provides.
  - The evidence in context forbids manually adding the Test.Build.props-provided items to a test csproj, and the claim asserts that prohibition.
- **PASS** Continuum Engine test projects use neither `Microsoft.NET.Test.Sdk` nor a VS runner because xunit.v3 test projects are self-executing.
  - The evidence bans Microsoft.NET.Test.Sdk and a VS runner and identifies xunit.v3 projects as self-executing, and the claim asserts the ban with that reason.
- **PASS** In Continuum Engine, xunit.v3 test projects are self-executing.
  - The evidence states xunit.v3 test projects are self-executing, and the claim asserts that same property.
- **PASS** In Continuum Engine, `global.json` pins the .NET SDK band.
  - The evidence says global.json pins the .NET SDK band, and the claim asserts that same pinning role.
- **PASS** In Continuum Engine, documentation must not quote a specific SDK or package version.
  - The evidence forbids quoting a specific SDK or package version in documentation, and the claim asserts that same documentation prohibition.
- **PASS** In Continuum Engine, the live SDK and package version values are read from `global.json` and `Directory.Packages.props`.
  - The evidence directs readers to global.json and Directory.Packages.props for live SDK and package values, and the claim asserts those files as the source of live values.
- **PASS** In Continuum Engine, code prefers the latest stable release of every package.
  - The evidence directs preferring the latest stable release of every package, and the claim asserts that same preference.
- **FAIL** Continuum Engine prefers the latest stable release of every package because the project tracks cutting edge deliberately. — wrong kind (should be Rule)
  - The evidence states a preference for latest stable releases with the cutting-edge reason, and the claim asserts the same preference and reason but as purpose rather than a rule with its reason.
- **PASS** In Continuum Engine, package versions are bumped in `Directory.Packages.props` only, never per-project.
  - The evidence limits package-version bumps to Directory.Packages.props only and never per-project, and the claim asserts that same only-and-never restriction.
- **PASS** In Continuum Engine, `.editorconfig` enforces indent style, braces (`true:error`), file-scoped namespaces, `var` preference and using placement.
  - The evidence lists indent style, braces, file-scoped namespaces, var preference and using placement as editorconfig enforcements, and the claim asserts that same list.
- **PASS** In Continuum Engine, `nuget.config` holds NuGet feed configuration.
  - The evidence describes nuget.config as NuGet feed configuration, and the claim asserts that same configuration role.
- **PASS** In Continuum Engine, versioning is pure semver only, such as `0.1.0`.
  - The evidence states pure semver only with 0.1.0 as the example, and the claim asserts pure semver only using 0.1.0 as such an example.
- **PASS** In Continuum Engine, versions never carry `-dev`, `-rc` or `-beta` suffixes.
  - The evidence bans -dev, -rc and -beta suffixes, and the claim asserts that versions never carry those suffixes.
- **PASS** In Continuum Engine, `scripts/` contains `sync-refs.ps1` and `sync-refs.sh`.
  - The evidence places sync-refs.ps1 and sync-refs.sh in scripts/, and the claim asserts that same scripts/ contents.
- **PASS** In Continuum Engine, `sync-refs.ps1` and `sync-refs.sh` synchronize upstream reference repos into `_ref/`.
  - The evidence says sync-refs.ps1 and sync-refs.sh synchronize upstream reference repos into _ref/, and the claim asserts that same synchronization behaviour.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** In client-side relay consumption, the lifecycle has three phases: Connect, then Run, then Dispose.
  - The evidence states the three-phase lifecycle as Connect → Run → Dispose and the claim restates those phases in order without adding anything.
- **PASS** In client-side relay consumption, `Channel<T>` bridges transport callbacks into async processing.
  - The evidence states that Channel<T> bridges transport callbacks into async processing and the claim repeats that function in full context.
- **PASS** In client-side relay consumption, completion is determined by counting terminal events.
  - The evidence imperatively says to count terminal events to determine completion and the claim states that determination method without adding a condition.
- **PASS** In client-side relay consumption, completion must never be determined by waiting for the channel or transport to close.
  - The evidence says not to wait for channel or transport close in the completion context and the claim expresses that prohibition as a must-never rule.
- **FAIL** In client-side relay consumption, the transport connection owner implements `IAsyncDisposable`. — wrong kind (should be Design)
  - The evidence states that the transport connection owner implements IAsyncDisposable and the claim repeats only that interface requirement, which describes structural design rather than a must-statement.
- **FAIL** In client-side relay consumption, the transport connection owner stores the connection and the subscription as fields. — wrong kind (should be Design)
  - The evidence states to store connection plus subscription as fields and the claim repeats only that field structure, which describes how the owner is built rather than a must-statement.
- **PASS** In client-side relay consumption, send and receive are fully decoupled via `Task.WhenAll`.
  - The evidence states send and receive are fully decoupled via Task.WhenAll and the claim repeats that mechanism exactly.
- **PASS** In client-side relay consumption, send does not block receive, and receive does not block send.
  - The evidence's 'Neither blocks the other' in the send-and-receive context supports the claim's mutual non-blocking statement without adding anything.
- **PASS** The reference implementation for client-side relay consumption is `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`.
  - The evidence gives the reference path and the claim identifies that same file as the reference implementation.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **FAIL** In Continuum Engine, when something isn't working end-to-end you decompose first and never guess, instead of keeping the full system restarted in hope of different output. — not standalone
  - The evidence states to decompose first, never guess, and not keep restarting hoping for different output, but the claim uses the pronoun 'you' instead of naming the developer as subject.
- **PASS** In Continuum Engine, the developer writes the smallest possible integration test that isolates the suspect layer.
  - The evidence directly states to write the smallest possible integration test that isolates the suspect layer, matching the claim exactly.
- **PASS** In Continuum Engine, the test that finds the bug in 2 seconds is always better than the 47th AppHost restart.
  - The evidence states the test that finds the bug in 2 seconds is always better than the 47th AppHost restart, matching the claim's comparison.
- **FAIL** In Continuum Engine, the developer uses the integration test harness that already exists rather than building another. — unsupported, unfaithful
  - The evidence says the integration test harness exists and to use it, but the claim adds that this is rather than building another, which the text does not state.
- **PASS** `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure.
  - The evidence states Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure, matching the claim exactly.
- **PASS** In Continuum Engine, the developer writes a focused test against the specific layer that's failing.
  - The evidence directly states to write a focused test against the specific layer that is failing, matching the claim.
- **PASS** In Continuum Engine, the developer runs the focused integration test written against the failing layer.
  - The section sequence writes a focused test and then says 'Run it', supporting the claim that the developer runs that focused test.
- **PASS** In Continuum Engine, the developer reads the assertion failure produced by the focused integration test.
  - The section sequence runs the test and then says 'Read the assertion failure', supporting the claim about reading the test's assertion failure.
- **PASS** In Continuum Engine, the developer fixes the code after reading the assertion failure.
  - The section sequence reads the assertion failure and then says 'Fix the code', supporting the claim that fixing follows reading it.
- **PASS** In Continuum Engine, a workflow that isn't processing is debugged by stripping the stack: the developer must not debug through Console → API → Temporal → Worker.
  - The evidence gives the Strip the stack heading and the prohibition on debugging through Console → API → Temporal → Worker when a workflow is not processing, matching the claim.
- **FAIL** In Continuum Engine, the developer connects a `TemporalClient` directly, starts a workflow, signals it and queries it. — wrong kind (should be Rule)
  - The evidence lists connecting a TemporalClient directly and starting, signalling and querying a workflow, but the claim presents this prescribed procedure as Behaviour rather than a Rule.
- **PASS** In Continuum Engine, if the workflow works when driven directly by a `TemporalClient`, the problem is upstream of the workflow.
  - In section context 'that' refers to the workflow driven directly via TemporalClient, and the evidence says if that works the problem is upstream, matching the claim.
- **PASS** In Continuum Engine, if the workflow fails when driven directly by a `TemporalClient`, the problem is in the workflow itself.
  - In section context 'it' refers to the workflow driven directly via TemporalClient, and the evidence says if it does not work the problem is in the workflow, matching the claim.
- **PASS** In Continuum Engine, debugging strips the stack by binary search rather than by full-stack prayer.
  - The evidence states 'Binary search, not full-stack prayer', supporting the claim that binary search is chosen over full-stack prayer for stripping the stack.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** The Continuum Engine's Coding Rules reference points to docs/STRUCTURE.md for the project layout.
  - The evidence links 'Project layout' to docs/STRUCTURE.md and the claim asserts exactly that mapping for the Continuum Engine Coding Rules reference, which is sound.
- **PASS** In Continuum Engine, the reference repos are listed in docs/REFS.md.
  - The evidence links 'Reference repos' to docs/REFS.md and the claim asserts exactly that the reference repos are listed there, which is sound.
- **PASS** In Continuum Engine, local models are documented in docs/models/LOCAL_LLM.md.
  - The evidence links 'Local models' to docs/models/LOCAL_LLM.md and the claim asserts exactly that local models are documented there, which is sound.
- **PASS** In Continuum Engine, the architecture is documented in docs/arch/MILESTONE_00.md.
  - The evidence links 'Architecture' to docs/arch/MILESTONE_00.md and the claim asserts exactly that the architecture is documented there, which is sound.

