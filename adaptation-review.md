# Can an LLM learn Early New High German well enough to translate fencing treatises?

21 December 2026 · Feasibility and literature review · No model training or quality scores yet

**Proceed with a controlled pilot.** We have enough source text to test continued pretraining and a substantial candidate bilingual collection for one fencing author. We have yet to demonstrate reliable translation on independent authors. The main cost is expert review across works, especially for general ENHG.

## Evidence from actual editions

### Strongest lead — Joachim Meyer, 1570

[Wiktenauer, revision 168318](https://www.wiktenauer.com/index.php?title=Joachim_Meyer&oldid=168318) puts the 1570 German transcription alongside Garber's English. Unlike the composite references in our [earlier inventory](data/README.md), these are tied to the same printed edition. This is printed fencing prose. Handwritten witnesses remain essential to the project's external test.

Meyer, Joachim. *Foundational Description of the Art of Fencing*. Translated by Rebecca L. R. Garber. Transcribed by Michael Chidester. Medford: HEMA Bookshelf, 2023. The page credits these layers under CC BY. Its [license template](https://www.wiktenauer.com/wiki/Wiktenauer:License_Templates) identifies [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) despite an older icon filename. The license assessment applies to those two credited layers only. The inventory contains locators and counts.

| Audit of downloaded HTML | Result |
|---|---:|
| Rows linking the English and German sources | 745 |
| At least 50 alphabetic characters per side | 742 |
| Unique German strings after markup removal | 741 |
| Sword / dusack / rapier / introductory material | 306 / 179 / 231 / 26 |
| Approximate German / English whitespace word counts | 94,917 / 102,713 |
| Rows over 200 German words | 107 |

I checked openings and endings across the three weapon sections. They corresponded topically. This does not certify full semantic alignment. Rows 1126 and 1127 repeat the German with different English. Review these together. A long row can span several instructions. Keep each whole passage in one partition even if subsequently split into sentences.

[Metadata CSV](data/meyer-candidates.csv) · [Inventory script](data/meyer_inventory.py). Save the linked revision as Joachim_Meyer.html and run the following from the repository root.

```sh
python3 data/meyer_inventory.py Joachim_Meyer.html > /tmp/meyer-check.csv
diff -u data/meyer-candidates.csv /tmp/meyer-check.csv
```

The script selects Garber and 1570 PDF links, removes source labels and superscripts and counts the remaining text. It preserves small-print German that would otherwise be lost. HTML row numbers depend on rendering. Use the chapter and PDF page fields to relocate passages. Footnotes and editorial additions need review before training.

### Other bilingual material

| Collection | What I could establish | Recommended role |
|---|---|---|
| [Ringeck](https://www.wiktenauer.com/wiki/Sigmund_ain_Ringeck) and [Pseudo-Danzig](https://www.wiktenauer.com/wiki/Pseudo-Peter_von_Danzig) | 16 Augsburg and 119 Kraków candidates. The Trosclair and Winslow English versions combine witnesses. The alternative Rasmusson translation overlaps 117 Kraków rows at the same length threshold but the site flags it as flawed. These are alternate readings of the same material. | Reserve for testing after independent translation of the exact witnesses. Do not count the 117 again. The selected original 135 rows use CC BY-NC-SA 4.0 credits. Keep separate from Meyer. |
| [Oxford, Luther's Sendbrief](https://editions.mml.ox.ac.uk/editions/sendbrief/) | The [2017 XML](https://editions.mml.ox.ac.uk/editions/sendbrief2017/) contains German only. The [2022 book PDF](https://users.ox.ac.uk/~fmml2152/Reformation/Luther1530-Sendbrief.pdf) contains facing German and English, with folio markers and commentary. I checked the extracted text. | One general prose work. Align by folio, manually remove notes and verify against the corresponding edition. The XML license does not establish English PDF reuse rights. |
| [GHDI, Twelve Articles, 1525](https://germanhistorydocs.org/en/from-the-reformations-to-the-thirty-years-war-1500-1648/ghdi%3Adocument-4323) | Downloaded both languages. Twelve identifiable article units. The first is roughly 158 German vs 72 English words. German continues beyond the English ending. English comes from a 1904–06 edition, German from a 1963 edition. | Useful for identifying source passages. Commission modern references or review omissions. Check [item-specific rights](https://germanhistorydocs.org/en/terms). |
| [Bullinger Digital](https://www.cl.uzh.ch/en/research-groups/texttechnologies/research/digital-humanities/Bullinger-Digital.html) | [Volk et al. 2024](https://aclanthology.org/2024.konvens-main.37.pdf) evaluated 201 sentences against modern **German** references. [Fischer and Volk 2025](https://aclanthology.org/2025.mtsummit-1.16/) generated English and German translations and evaluated names. I found no released aligned human English test set in those papers. | Source text and editorial evidence. Exclude Latin or label mixed passages. Model translations cannot serve as independent references. |

**Bottom line:** 877 candidate fencing rows across the two inventories. They differ in provenance and cannot simply be pooled. No general-purpose, independently verified ENHG–modern English training corpus emerged from this search. The one large clean-looking lead is one author and one English translator.

## What adaptation research actually supports

Continued pretraining (CPT) updates an existing model by predicting tokens in historical text. Supervised fine-tuning (SFT) teaches the translation task using paired examples. An encoder that distinguishes historical senses and a generative model that produces faithful English solve different tasks.

| Evidence | Finding and implication |
|---|---|
| [GHisBERT, 2023](https://aclanthology.org/2023.lchange-1.4/) | Historical German BERT trained from scratch performed well on lexical similarity across ten stable concepts. Relevant to historical representations and retrieval. No direct English translation result. |
| [MacBERTh, 2021](https://aclanthology.org/2021.nlp4dh-1.4/) and [historical Danish and Norwegian models, 2024](https://aclanthology.org/2024.lrec-main.431/) | From-scratch historical English pretraining beat adaptation in the first study. Continued pretraining performed best on historical sentiment and sense disambiguation in the second. The benefit varies by task and corpus. |
| [Early Modern Dutch temporal generalization, 2025](https://aclanthology.org/2025.findings-acl.1060/) | Model size alone was a poor guide to historical performance. Include a small adapted model and evaluate across time and sources. |
| [Emergent Abilities under Continued Pre-training, ACL 2025](https://aclanthology.org/2025.acl-long.1547/) | English replay helped preserve in-context learning even when validation perplexity failed to reveal forgetting. Evaluate English output and instruction following independently of ENHG loss. |
| [Interlinear pretraining for MT, NAACL 2024](https://aclanthology.org/2024.findings-naacl.42/) | Uses bilingual information during pretraining and later supervised tuning. Improvements from such a pipeline cannot be attributed to monolingual exposure alone. |
| [MITRA-MT, WMT 2026](https://aclanthology.org/2026.wmt-main.26/) | A close classical-language precedent. Qwen3.5-9B underwent CPT on 22.6 billion tokens followed by translation tuning and preference optimization. Its MITRA-SFT comparison removes preference optimization, not CPT. Its scale and design do not establish effectiveness at ReF scale. |
| [Ancient to Modern Greek, LREC 2026](https://aclanthology.org/2026.lrec-1.684/) | Built 132,481 sentence pairs through multi-stage alignment and improved translation with tuning. Adopt its alignment checks. Its reported gains cannot be extrapolated to hundreds of passage rows. |
| [Akkadian translation, MRL 2026](https://aclanthology.org/2026.mrl-1.11/) | Apparent differences between model families shrank after tuning learning rates separately. Give each condition the same development search budget. |
| [Back-Translation Still Matters, 2026 preprint](https://arxiv.org/abs/2610.18818) | Back-translation beat CPT in studied low-resource settings, especially into the low-resource language. Our plentiful unpaired data is on the source side. Generating English from ENHG is forward translation or self-training. True back-translation would generate ENHG from English and risks introducing modern German forms. |

The most relevant gap is whether **a modest amount of monolingual ENHG exposure improves English translation on unseen works beyond what an equal amount of bilingual supervision already provides**. The targeted search covered ENHG and Frühneuhochdeutsch, historical language models, adaptation, translation, parallel editions and low-resource MT. I found no controlled result answering this exact question. That is a candidate contribution, not a priority claim.

## Full monolingual archive audit

Downloaded [ReF v1.0.2](https://zenodo.org/records/5793616), verified the publisher's MD5 and scanned all 216 XML files. [Source inventory](data/ref-sources.csv) records the source ID, subcorpus, date, medium, region and title. For reproduction run `python3 data/ref_inventory.py ReF-v1.0.2.tar.gz > /tmp/ref-check.csv` and compare against the CSV. Metadata derived from Wegera, Solms, Demske and Dipper, *Reference Corpus of Early New High German*, v1.0.2. The archive README and LICENSE specify [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Zenodo API instead reports CC BY 4.0. Retain the archive's share-alike terms for the derived inventory and check with the maintainers before distributing adaptations.

| Layer | XML files | Units observed |
|---|---:|---:|
| Halle (MLU) | 136 | 2,046,529 token elements |
| Bochum (RUB) | 54 | 1,060,667 token elements |
| Potsdam (UP) | 26 | 600,569 syntactic terminal elements |

All 26 UP source IDs also occur in the first two layers. Different segmentation and excerpt boundaries are possible. Start with **190 distinct MLU/RUB IDs, 97 manuscripts and 93 prints, totaling 3,107,196 XML token elements**. Do not add UP blindly or concatenate the raw XML. Extract one surface representation per token, preserve line information separately, and inspect abbreviation handling. Count actual subword tokens after choosing a model and removing evaluation works. IDs do not guarantee independent textual families.

Two promising links across collections merit alignment work. Neither is included in the 877 count.

- **F022** — Kottannerin's memoirs. [GHDI's English excerpts](https://ghdi.ghi-dc.org/pdf/eng/Doc.1-ENG-Kottannerin_en.pdf) credit Maya Bijvoet Williamson. Match the precise episodes against ReF before counting anything.
- **F234** — Hans Staden's 1557 account. [English editions](https://en.wikisource.org/wiki/True_History_%28Hans_Staden%29) include Tootal (1874) and Letts (1929). These are historical translations. Check omissions and update dated English through independent review. Hold out both XML versions of each ID if used for evaluation.

## Proposed experiment

**First decide what the paper can claim.** Training translation on Meyer and testing on other fight books measures transfer between fencing authors. To test general ENHG learning transferring into fencing, exclude fencing entirely from adaptation, prompts and retrieval for the primary condition. Use Meyer supervision as a separate domain-specific experiment.

1. Audit 30 Meyer rows, ten per weapon section, sampling short and long examples. Record one-to-one, split/merge, addition, omission, unclear source and terminology disagreement. A proposed working threshold is 24/30 usable with no substantial retranslation. If lower, repair alignment before tuning. This is a feasibility rule, not a statistical guarantee.
2. Before training, create a small external test with 20 exact-witness fencing passages from the other traditions and 20 general passages across several works. Translate directly from ENHG, with independent technical review where relevant. Include ordinary passages alongside difficult terms. Keep all recensions, translations and shared verses in one partition. Exclude evaluation works from ReF, including parallel editions. Check for near-duplicates across the remaining sources. Public material may already occur in base-model pretraining.
3. Select one multilingual open-weight model after a zero-shot check. Use the same initial checkpoint and translation prompt. Compare **A** unadapted, **B** ENHG CPT only, **C** Meyer translation SFT only and **D** ENHG CPT then identical Meyer SFT. B minus A tests unsupervised transfer. D minus C measures additional benefit once bilingual data are available. If positive, repeat with an equal-token modern German CPT control and equal total update budgets to distinguish historical learning from more optimization. Compare retrieval from eligible examples against tuning.
4. Begin CPT with a short pass over the eligible corpus, checking held-out ENHG loss and English instruction following throughout. Try English replay if capabilities decline. Use the same limited development tuning budget per condition, freeze the test before model selection and repeat promising configurations with independent seeds. Delay older German curricula until there is evidence of a benefit from ENHG itself.
5. Blind reviewers to system identity. Report overall meaning preservation, omissions and unsupported additions on all passages. On fencing also score actor, condition, sequence, and term sense where present. Use chrF as a secondary indicator. Report paired improvements and regressions by work. Forty test passages support diagnosis, not a sweeping generalization claim.

**Decision:** start with the source audit and unadapted translation baseline. If reliable independent English references cannot be made, use the data for a Meyer-specific study and state that limitation. No evidence currently justifies scaling up CPT before this check.
