# Phase 1 data card · 22 December 2026

Run from the repository root with Python 3 and curl. Pass a cache directory as the optional first argument to fetch.sh to reuse downloads.

```bash
bash data/fetch.sh
python3 data/ridges_dev.py
```

[Preparation](prepare.py) validates the extracted Meyer text hash, frozen [split manifest](meyer-splits.csv), cross-split matches and RIDGES file hashes. Generated texts stay in the ignored local/ directory. Preserve this card with any copies.

## Meyer · ENHG to modern English

[Wiktenauer revision 168318](https://www.wiktenauer.com/index.php?title=Joachim_Meyer&oldid=168318). Joachim Meyer, 1570, *Foundational Description of the Art of Fencing*, transcribed by Michael Chidester, translated by Rebecca L. R. Garber, HEMA Bookshelf, 2023. Both selected credits display the attribution badge linked to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) by the [site template guide](https://www.wiktenauer.com/wiki/Wiktenauer:License_Templates). This card covers the two text columns only. No images are included.

| Split | Chapters | Sword | Dusack | Rapier | Pairs | German words | English words |
|---|---:|---:|---:|---:|---:|---:|---:|
| Train | 23 | 211 | 115 | 158 | 484 | 63,387 | 67,857 |
| Dev | 7 | 35 | 25 | 38 | 98 | 11,725 | 12,949 |
| Test | 10 | 44 | 39 | 35 | 118 | 14,252 | 15,557 |

Words are whitespace-delimited. Files meyer-train.jsonl and meyer-dev.jsonl contain id (HTML row), chapter, pages (PDF locators), de and en. Use meyer-test.jsonl for inference and join meyer-test-references.jsonl by id only during scoring. Index train only.

[Extraction](meyer_inventory.py) pairs unique Garber and 1570 cells in the same row, removes markup, superscripts and selected small labels, decodes entities and collapses whitespace. Preserve spelling, inline headings and bracketed editorial additions. No sentence splitting or merging. Of 745 candidates, three failed the minimum of 50 letters on both sides. Of the remaining 742, exclude 40 dedication, foreword and sword introduction rows and both copies of a duplicated German passage with differing English (1126–1127). No retained pair exceeds a 2:1 alphabetic length ratio in either direction.

Chapters were assigned explicitly without randomization to cover all weapons and preserve the tokenizer pilot's three training and three development chapters. Earlier descriptive tokenizer counts used the whole corpus. This is a within-book holdout. Public text may have appeared in model pretraining.

On each side separately compare NFC case-folded word sequences without punctuation for exact matches and unique contiguous four-word sets for containment. Flag an intersection covering at least 70% of the smaller set. Only 1126–1127 matched. This will miss some paraphrases and shorter reused instructions.

A spot check compared opening and closing excerpts for gross topic and boundary agreement. No obvious row shift appeared in the following 30 train/dev pairs. This does not certify complete alignment, translation accuracy or specialist terminology.

- Sword 940, 947, 955, 963, 972, 980, 988, 996, 1004, 1012
- Dusack 1234, 1238, 1242, 1246, 1250, 1254, 1283, 1287, 1291, 1295
- Rapier 1421, 1434, 1449, 1502, 1515, 1529, 1543, 1556, 1570, 1584

## RIDGES · German spelling normalization

Use for historical to normalized German only. Credit the [RIDGES project](https://www.linguistik.hu-berlin.de/en/institut-en/professuren-en/korpuslinguistik/research/ridges-projekt) and [Bollmann 2019](https://aclanthology.org/N19-1389/). [HistNorm](https://github.com/coastalcph/histnorm/tree/0eac17927d3a3fa5cc4e2472d57f3acca41c6655) labels RIDGES CC BY 3.0 but its link points to [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Verify the applicable terms before redistribution. Keep raw copies local.

| Split | Raw nonblank lines | Usable pairs | Distinct historical forms | Changed forms by occurrence |
|---|---:|---:|---:|---:|
| Train | 48,988 | 48,987 | 10,532 | 26,178 |
| Dev | 11,329 | 11,329 | 3,785 | 6,050 |
| Test | 11,253 | 11,251 | 3,683 | 6,005 |

Original german-ridges.*.txt files remain byte-identical. Derived ridges-*.tsv files preserve order, blank boundaries, spelling and partitions. Exclude one-field train line 16413 and three-field test lines 8257 and 10671 (one-based physical lines). The [published evaluator](https://github.com/coastalcph/histnorm/blob/0eac17927d3a3fa5cc4e2472d57f3acca41c6655/scripts/evaluate.py) unpacks two tab-separated fields. Reconcile exclusions and preprocessing with any published competitor before claiming equivalent scores or a record.

[Development sanity check](ridges_dev.py) uses case-sensitive word accuracy and the mean of per-word Levenshtein distance divided by gold word length. Identity achieves 46.597% accuracy and 19.107% CER. The most frequent training target per exact form (first observed tie break, identity fallback) achieves 82.408% and 5.620%. No test predictions were scored.
