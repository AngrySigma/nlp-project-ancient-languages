# Is there a research gap in interpreting German fencing treatises?

21 December 2026 · Targeted literature and resource review

**Verdict — pursue a small feasibility study.** The broad idea has substantial precedent. A promising contribution is to measure whether an ENHG-to-English system can separate what a fencing verse states from what different historical commentators add. I found evidence that this distinction matters, but no directly matching published evaluation in the sources reviewed. Whether models actually fail often enough to justify a paper remains an empirical question.

## What already exists

| Prior work | Overlap with the proposal | What remains to test |
|---|---|---|
| [Volk et al., KONVENS 2024](https://aclanthology.org/2024.konvens-main.37.pdf) | LLM translation of ENHG correspondence into modern German, including editorial lexical help. References for 201 sentences from ten letters. | An editor's vocabulary hint and a historical commentator's interpretation have different evidential status. |
| [Fischer and Volk, MT Summit 2025](https://aclanthology.org/2025.mtsummit-1.16/) | English and German translations of historical letters in ENHG and Latin, with evaluation of names. | English as the target language cannot establish novelty. Which implied participants or actions survive translation? |
| [Wiktenauer, Pseudo-Hans Döbringer](https://www.wiktenauer.com/wiki/Pseudo-Hans_Doebringer) | Documents multiple English translations of material in MS 3227a. | Identify the particular unresolved passages researchers need. A general shortage of English translations has not been demonstrated. |
| [Talaga, University of Bern project methods report](https://www.maxqda.com/blogpost/corpus-based-linguistic-research) | Used lexical searches and contextual coding across German fight books to investigate specialized meanings, including *uffheben*. This is a practitioner-facing methods account, not a model benchmark. | Can a model reproduce a defensible contextual reading and identify what evidence supports it? |
| [Wiktenauer, Schaydelhaw case study](https://www.wiktenauer.com/wiki/Case_Study%3ASchaydelhaw) | Compares glosses attributed to Ringeck and Seydenfaden with illustrations. It demonstrates that interpretations within a tradition can differ. | Can a system keep the commentators' readings separate when translating the shared material? |
| [Burkart, Acta Periodica Duellatorum](https://bop.unibe.ch/index.php/apd/article/view/6987) | Explains why records of embodied skill leave parts of practice unrecoverable. | Distinguish a claim warranted by the wording from a plausible physical reconstruction. A practitioner can assess plausibility without settling historical intent. |
| [Trier, Fight Books project](https://www.chest.uni-trier.de/projekte/fightbooks/) | Studies textual transmission of martial knowledge and plans a database. | Check for overlapping annotations or releases before building a new resource. |

There is precedent for the computational methods too. [ContraCAT](https://aclanthology.org/2020.coling-main.417/) tests translation of context-dependent references. [Mehrparvar and Pezzelle](https://aclanthology.org/2024.mrl-1.26/) study ambiguity in multilingual translation. [AttributionBench](https://aclanthology.org/2024.findings-acl.886/) evaluates support for claims in cited evidence. [TermJudge](https://aclanthology.org/2026.wmt-main.6/) evaluates terminology in context. The potential contribution is a historical test in which changing the commentator changes what can be asserted while the underlying verse stays fixed.

## A test that could disprove the idea

Start with the Schaydelhaw comparison as a **discovery lead**. Check the original ENHG witnesses and folios before annotating. An English translator's wording, a variant verse or an illustration could explain an apparent difference. The published comparison alone does not establish a usable pair.

1. Find a shared ENHG passage and two glosses. Document variant readings. Exclude pairs from the controlled comparison if the underlying wording differs in a way that affects the question. Keep verse, gloss, modern translation and practitioner inference in separate fields.
2. Before seeing model outputs, an ENHG reader and a fencing specialist identify small claims about actor, timing, direction, conditions or term sense. For each source record **supported**, **contradicted** or **unspecified**, with exact words and folio. Absence of detail is not contradiction. Keep unresolved disagreements visible.
3. Give the same model the verse alone, the verse with gloss A, and the verse with gloss B in fresh sessions. Ask for the same English translation of the verse plus a separate English explanation of what the commentary adds. Hide modern translations. Compare a plain prompt with one requiring evidence for each interpretation.
4. Include stable details shared by the glosses, details unique to one, and details neither supplies. This catches systems that always hedge or simply repeat whatever context they receive.
5. Blind reviewers to model and prompt. Count unsupported details attributed to the verse, correct attribution of gloss-specific details, and retention of explicit facts. Report paired counts by passage family. Score English meaning separately. A model that omits everything must not win by avoiding unsupported claims.

**Illustrative scoring rule.** If the verse leaves the actor open and only A identifies the opponent, the explanation should credit A. The verse translation should preserve uncertainty. Carrying the opponent into B without support is an error even if the movement seems plausible. This example is hypothetical.

## Feasibility and stopping criteria

- Inventory six candidate passage groups across more than one section. Record how many have comparable underlying text, distinct glosses and independently supportable claims. A single section split into many claims remains one case.
- If the reviewers cannot identify repeatable distinctions, revise the labels or report a philological case study. If comparable pairs are scarce, test a verse with and without its own gloss and narrow the claim to that setting.
- If models already handle the contrasts, report the baseline and avoid inventing a model failure. If source attribution fails consistently across independent passages, test whether evidence-linked analysis reduces errors while preserving explicit content.
- If the intended users mainly need untranslated prose without glosses, reconsider the paired design. Start from their disputed passages and evaluate term interpretation against independent ENHG usage examples instead.

## Search coverage and uncertainty

The review searched English and German web indexes for ACL Anthology papers, historical fencing scholarship, university projects, practitioner editions and public software. Query families included “Early New High German translation LLM”, “Fechtbücher Fachsprache Korpus”, “Fechtbuch KI Übersetzung”, “Liechtenauer parallel glosses”, “HEMA Wiktenauer RAG”, “machine translation ambiguity” and “claim attribution”. It did not exhaust print editions, dissertations, private HEMA projects or unindexed datasets. No model was run and no manuscript pair has been validated. Before submission, follow citations from the closest studies and check for updated project releases.

**Defensible proposal wording:** We investigate whether English translations and analyses of Early New High German fencing instructions preserve the distinction between the wording of a passage and interpretations supplied by individual historical commentators.
