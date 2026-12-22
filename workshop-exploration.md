# Ancient language processing research

The current [paper proposal](proposition.md) studies ENHG-to-English translation and the interpretation of ambiguous terms in fencing treatises. See the [data audit](adaptation-review.md) and [Talaga literature review](talaga-literature.md).

## Initial workshop exploration (archived)

Original shortlist for [ALP 2027](https://www.ancientnlp.com/alp2027/), reviewed 21 December 2026. This shortlist predates the ENHG project.

**Initial candidate — When do parallel Latin inscriptions mislead a restoration system?** Test whether agreement among independently retrieved texts can tell an editor when to trust a suggested completion. This has an accessible baseline, an identifiable user and a useful outcome even if a simple method wins.

## What fits the workshop

The [preliminary call](https://www.aclweb.org/portal/content/third-workshop-ancient-language-processing) covers writing from roughly 3400 BCE to 800 CE. It highlights scarce or disputed evidence, visual processing, small and large models in scholarly work, and reproducibility. Kyoto, August 2027. The [organizers](https://www.ancientnlp.com/alp2027/) list **1 April 2027 provisionally**. Check the second call before planning submission. Exploratory and shared-task papers get four pages, full papers eight. Review is double-blind.

I ranked projects for a small team starting without custom annotations or guaranteed large GPUs. The literature review is selective. Each proposed contribution still needs a focused novelty check.

| Rank | Question | First experiment | Main risk |
|---|---|---|---|
| 1 | Can parallel texts agree on a wrong Latin restoration? | Sparse retrieval and voting on masked spans | Copies inflate agreement |
| 2 | Can a Greek tagger flag which words need review in a new work? | Character features and confidence thresholds | Work boundaries and annotation differences |
| 3 | Does Classical Chinese difficulty transfer between poetry and prose? | Ordinal regression versus classification | Shared-task data and rules |
| 4 | Which cuneiform OCR mistakes change a translation? | Controlled edits to transliterations | Image alignment and access to fixed translator |

## Where the field leaves room

- **Linguistic annotation.** [ALP 2023](https://aclanthology.org/volumes/2023.alp-1/) included a [cuneiform tagging and lemmatization pipeline](https://aclanthology.org/2023.alp-1.23/) and [evaluation on unedited Greek poetry](https://aclanthology.org/2023.alp-1.13/). [ALP 2025](https://aclanthology.org/volumes/2025.alp-1/) included ByT5 lemmatization for cuneiform. A practical next question is how much manual review a model saves when the text changes.
- **Historical inference and evaluation.** ALP 2025 also covered Qumran authorship, biblical dating and evaluation of Ancient Chinese translation. These illustrate a recurring design problem. A model can reproduce an editor's label without resolving a historical question. Prefer a measurable claim about a specific decision, with disagreement and uncertainty visible.
- **Restoration and retrieval.** [Aeneas](https://www.nature.com/articles/s41586-025-09292-5) already retrieves parallels, restores Latin inscriptions and evaluates historians working with assistance. Retrieval itself is established. The narrower opportunity is to measure how repeated wording affects the reliability of evidence for a particular gap.
- **Vision and educational NLP.** The [two 2027 shared tasks](https://www.ancientnlp.com/alp2027/shared_tasks/) offer common evaluation. They also constrain data, timing and permitted models. Keep independent research viable until those details are confirmed.

## 1. Latin restoration with conflicting evidence

Imagine several funerary inscriptions with the same opening and closing. The formula may be predictable while the name between them varies. Five similar records may even repeat the same text. Would five votes justify showing a single completion?

**Hypothesis.** Counting one vote per distinct text family reduces confident errors compared with counting every record, especially when many close matches share a formula. It could also discard useful evidence of common wording.

**Data.** The [Latin Epigraphic Dataset](https://deepmind.google/blog/aeneas-transforms-how-historians-connect-the-past/) contains over 176,000 inscriptions. The [release](https://github.com/google-deepmind/predictingthepast) links led.json and describes separate source terms including CC BY-SA for EDH. Inspect fields, editorial markup, provenance and split identifiers before sampling. Publish code and record IDs first. Check redistribution terms before including text.

**Pilot protocol**

1. Preserve released splits if available. Otherwise group records by object ID and normalized exact text before splitting. Audit near matches manually. Distinguish duplicate records of one object from genuinely distinct objects sharing a formula.
2. Start with 500 eligible development inscriptions using a fixed seed, one known-length gap of 3–8 letters per inscription. Mask only observed text, excluding editorial supplements, abbreviations with uncertain expansion and existing damage where identifiable. Log exclusions. Keep test data untouched.
3. Retrieve 20 training texts with character TF–IDF using visible context only. Align left and right flanks and extract matching-length candidates. Record retrieval failures. Compare a character n-gram model, best match, ordinary vote and one vote per near-duplicate cluster. Build clusters from training texts only.
4. Use the winning vote share as confidence. Compare error at matched coverage, including 50% if attainable. Report the fraction receiving any candidate, exact match, character edit distance and paired bootstrap intervals by inscription. Compare with nearest-match similarity alone.
5. For the same queries remove the closest family from the retrieval index, then repeat with a random family of comparable size removed. Break down by gap length and visible-context similarity. Inspect high-confidence failures with evidence IDs. Treat similarity clusters as computational proxies, never as proof of common origin.

**Decision after pilot.** Continue if enough queries have multiple distinct candidate sources to compare voting methods and results are stable across plausible clustering thresholds. If few do, inspect alignment failures before scaling. If coverage stays low, switch to project 2. A graph extension is worthwhile only if connections among supporting inscriptions add information beyond deduplication and similarity.

**Claim boundary.** Synthetic gaps measure recovery of known readings. A different completion can be plausible. Claims about real damage require separate evaluation on documented restorations with expert review. Before committing, check Aeneas supplementary experiments and subsequent work specifically for family removal, agreement-based abstention and formula-stratified results.

## 2. Ancient Greek morphology under a fixed review budget

[Existing Greek tagging work](https://aclanthology.org/2021.latechclfl-1.15/) provides context. Start with [UD Ancient Greek Perseus](https://universaldependencies.org/treebanks/grc_perseus/index.html) (CC BY-NC-SA 2.5). Verify work IDs and dates. Hold out entire works within one annotation scheme, reserving separate works for threshold selection.

- Predict grammatical case on gold noun and adjective tokens. Compare a most-frequent-case lookup with suffix backoff and a character n-gram classifier with neighboring words.
- Send 10% of tokens for simulated review. Compare random selection, unseen forms, low confidence and model disagreement. Measure the fraction of all errors caught and remaining errors per 1,000 tokens, by work and by ambiguous versus unseen form.
- Test whether the ranking learned on one work survives another. Compare against a frequency-only ranking to isolate the value of confidence. Report variation across works. Gold POS simplifies the task and simulated correction cannot establish actual time saved.

This is the lowest-cost independent option. If work IDs are unavailable, recover source references before making transfer claims.

## 3. Classical Chinese difficulty as an ordered outcome

[EvaHan 2027](https://www.ancientnlp.com/alp2027/shared_tasks/) specifies ten difficulty levels for poetry and prose. Ask whether a model learns a transferable scale or mainly recognizes genre and length.

Compare length alone, character rarity estimated on training data, and character n-grams with ordinary versus ordinal classifiers. Preserve the official split and metric. On development data match length distributions, hold out authors where metadata permits and test across genres on shared levels. Report mean absolute level error and mistakes of three or more levels. Check label definitions first. If levels encode curriculum placement, limit conclusions to that outcome.

## 4. Cuneiform OCR and downstream translation

[EvaCun 2027](https://www.ancientnlp.com/alp2027/shared_tasks/) includes VLM-only and open tracks plus a downstream evaluation with a fixed translation model. Study whether equal recognition error rates conceal different translation losses.

From aligned development predictions, estimate rates of sign substitution, deletion and boundary errors. Inject each separately at matched edit rates into clean transliterations. Compare translation score changes against reference translations and validate the ranking on actual OCR errors. Stratify by era if sample sizes permit. A fixed translator measures sensitivity of that system alone. Confirm access to the translator, references and permitted track inputs before investing in OCR training.

## First research milestone

Produce a Latin data audit, a table of candidate coverage and error by voting method, and ten inspectable disagreements. Record dataset version, normalization, seed, split IDs and retrieval evidence for every example. Decide whether the result supports a four-page evaluation paper before training a larger model.
