# Expanded Phase 1 data card

The [original data card](phase1.md) defines Meyer and RIDGES. Their frozen partitions are unchanged. Run from the repository root with Python 3.11+, curl, sha256sum and Poppler pdftotext. Keep archives and generated data in the ignored data/local directory. The first command is only needed if the original files are absent.

```bash
bash data/fetch.sh
bash data/expanded.sh
python3 data/ridges_dev.py ridges anselm
# Optional, with tokenizers==0.22.2
python3 data/screened_bpe.py
```

[Downloads](expanded.sh) cache inputs in local/expanded-raw. [Extraction](expand.py) validates Anselm partitions, ReF identifiers and fencing locators. Each JSONL row contains a source id and de, plus en when bilingual. Counts below describe the pinned copies. The review files and synthetic letters must stay separate from Meyer references.

## Historical language adaptation

[ReF 1.0.2](https://zenodo.org/records/5793616) supplies 190 Halle and Bochum documents with 3,218,542 diplomatic XML units in ref-core.jsonl. Preserve document boundaries and join diplomatic forms with spaces. XML unit and whitespace counts differ. The 26 Potsdam files in ref-potsdam.jsonl contain 600,569 syntactic terminals. All 26 IDs already occur in the core. Keep these alternate layers separate. See [source metadata](ref-sources.csv). The archive states CC BY-SA 4.0, while the repository metadata differs. Keep the archive attribution and terms with local derivatives.

**Use ref-core-train.jsonl for new training** (189 documents, 3,212,354 diplomatic units). [Screening](screen.py) excludes whole documents or letters sharing any 12 consecutive German words with Meyer dev/test, four review collections, or historical inputs of either normalization dev/test set. NFC, case folding and alphanumeric word extraction precede matching. Normalization inputs are scanned as continuous streams within each partition. This conservative check can flag formulaic phrases and miss variant spellings or shorter matches.

[Exclusion log](excluded-overlaps.csv) identifies F310, St. Anselmi Fragen an Maria, with 469 windows matching Anselm dev and 531 matching test. Earlier custom tokenizers saw its source text. For Anselm evaluation use the new local/ref-screened-16k.json or the model's native tokenizer. The rebuilt BPE uses 512 space-delimited units per training chunk, a new vocabulary and the same byte BPE settings. Existing adapted vocabularies remain exploratory.

## German spelling normalization

[Anselm via HistNorm](https://github.com/coastalcph/histnorm/tree/0eac17927d3a3fa5cc4e2472d57f3acca41c6655/datasets/historical/german) contains historical religious texts. Credit the Anselm project and [Bollmann 2019](https://aclanthology.org/N19-1389/), CC BY-SA 3.0 per HistNorm. The files anselm-{train,dev,test}.tsv preserve all original bytes and assignments. Counts come from the files. Each row has historical and normalized forms separated by a tab.

| Split | Pairs | Unique inputs | Changed occurrences |
|---|---:|---:|---:|
| Train | 233,937 | 24,892 | 164,722 |
| Dev | 45,996 | 7,620 | 32,122 |
| Test | 45,999 | 7,647 | 31,909 |

Using the same [development checks](ridges_dev.py) as RIDGES, identity achieves 30.163% accuracy and 28.554% mean word CER. The training dictionary achieves 83.409% and 6.546%. No test predictions were scored.

## Synthetic bilingual training candidate

[Letter TEI](https://github.com/bullinger-digital/bullinger-korpus-tei/tree/cc94710da3efa42f0c3e93121e2e8682c221e2be) and [English translations](https://github.com/bullinger-digital/bullinger-translations/tree/2935cf97a322a2ea293ea57f3b640eb3091daba2) from Bullinger Digital, University of Zurich. The project generated English with GPT-4o using contextual material and did not manually verify it. Use this collection only in a separate synthetic-data experiment.

[Extractor](bullinger.py) matched 8,567 English body records by letter ID. It requires a sole German language declaration with usage 1000, German sentence tags, at least 20 words per side, a length ratio up to 2 and a unique German text. It removes editorial notes, deletions and running matter, preferring original readings where encoded. Letter-level alignment can hide omissions, embedded foreign phrases or hallucinations. The metadata filter can also discard usable multilingual letters. All 559 selected letters passed the German overlap screen. bullinger-synthetic-train.jsonl contains 230,373 German and 244,760 English whitespace words. Keep separate from human references and report results with and without synthetic supervision.

The TEI README specifies [CC BY-NC-ND 3.0 CH](https://creativecommons.org/licenses/by-nc-nd/3.0/ch/). Distribution of transformed texts and the translation repository's terms require separate review. No permission for public release of these processed files is assumed.

## Independent evaluation candidates

| Local file | Rows | Unit and limitations |
|---|---:|---|
| ringeck-review.jsonl | 16 | Augsburg source cells paired with Trosclair's composite English |
| danzig-review.jsonl | 119 | Kraków source cells paired with Winslow's composite English |
| luther-review.jsonl | 38 | PDF spreads 29–66 with German and English facing pages |
| twelve-review.jsonl | 12 | Article 1 through conclusion, aligned by order across editions |

The [fencing credits and licenses](README.md) cover the selected CC BY-NC-SA 4.0 columns. The [inventory](candidates.csv) gives each locator. Check witness differences and repeated verses, then obtain expert translations for the exact German witnesses before scoring.

For [Luther's Sendbrief](https://users.ox.ac.uk/~fmml2152/Reformation/Luther1530-Sendbrief.pdf), edited by Howard Jones and Henrike Lähnemann, the extractor splits spreads at their horizontal midpoint and filters headers and smaller notes by PDF coordinates and glyph height. Check dropped text, line breaks, footnotes and page boundaries before passage alignment. For [GHDI's Twelve Articles](https://germanhistorydocs.org/en/from-the-reformations-to-the-thirty-years-war-1500-1648/ghdi%3Adocument-4323) the German and English sources differ in edition and coverage. Review omissions, especially article one and the conclusion. Verify [GHDI terms](https://germanhistorydocs.org/en/terms) and Oxford translation rights before sharing. All 185 units remain review candidates. Exclude them from training, retrieval and automatic reference scoring until validated.
