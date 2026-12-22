# Tokenizer benchmark · 22 December 2026

**Gemma 3 used the fewest total tokens on the Meyer pairs.** Its 155,926 German tokens are 10.4% fewer than Qwen3’s 174,019. The difference shrinks to 6.5% when adding the English references. This measures sequence length. Model quality, speed, memory and normalization accuracy require separate experiments.

| Tokenizer | Meyer German tokens/word | German split % | English tokens/word | Total pair tokens | RIDGES overhead | Anselm overhead |
|---|---:|---:|---:|---:|---:|---:|
| Gemma 3 4B IT | 1.501 | 37.99 | 1.027 | 275,751 | +33.31% | +37.81% |
| Llama 3.1 8B | 1.690 | 45.88 | 1.042 | 294,878 | +45.67% | +54.20% |
| Qwen3 8B | 1.692 | 45.95 | 1.042 | 295,076 | +36.35% | +46.31% |
| Mistral 7B v0.3 | 1.824 | 52.41 | 1.082 | 312,474 | +32.87% | +39.17% |
| mT5 | 1.697 | 53.00 | 1.327 | 324,412 | +15.93% | +18.70% |
| ReF BPE 16k | 1.526 | 34.85 | 2.069 | 390,730 | −4.94% | +1.87% |
| ByT5 bytes | 5.976 | 100 | 5.440 | 1,156,187 | +5.64% | +3.46% |

[Summary CSV](summary.csv) · [Full metrics](metrics.csv) · [Training code](train.py) · [Benchmark](benchmark.py)

## Reading the results

- **Fertility and split rate** count isolated lexical words with one preceding space to simulate a non-initial position. Words are maximal runs of Unicode letters with attached combining marks. All occurrences are weighted equally. ByT5 counts raw UTF-8 bytes including that space, so its split rate is 100% by construction. The space particularly penalizes byte counts. Full-text totals are preferable for resource planning.
- **Pair tokens** sum normal whole-passage encoding on both sides, including punctuation, excluding prompts, model-added special tokens, padding and truncation. These totals need not equal isolated-word fertility times word count. Gemma’s 95th percentile German passage used 456 tokens, maximum 1,717. Budget for retrieved examples and output separately.
- **Overhead** is 100 × (historical full tokens / normalized full tokens − 1) on aligned German development material. For example Gemma used 21,651 versus 16,241 on RIDGES. English translations are never used as normalized German. A negative number means the historical version used fewer tokens.
- **Round-trip check** compares each isolated word with its decoded spelling after trimming spaces. mT5 changed 22.749% of historical RIDGES and 20.075% of Anselm word occurrences, including conversion of long ſ to s. Qwen changed four RIDGES occurrences through equivalent Unicode composition. Other tested tokenizers preserved the checked words. This is preprocessing, not learned spelling correction.
- **Recommendation** compare Gemma and Qwen on actual translations before choosing. Keep each model’s native tokenizer. The custom tokenizer provides a reference for a model trained from scratch. It cannot replace a pretrained vocabulary without training corresponding embeddings.

## Inputs and boundaries

All 742 [Meyer candidates](../../data/meyer-candidates.csv), including the repeated row, were used for this descriptive audit (94,898 German and 103,358 English lexical occurrences). The 1570 transcription by Michael Chidester and English translation by Rebecca L. R. Garber are from Joachim Meyer, *Foundational Description of the Art of Fencing*, HEMA Bookshelf, 2023, [Wiktenauer](https://www.wiktenauer.com/index.php?title=Joachim_Meyer&oldid=168318). Text extraction follows the [data review](../../adaptation-review.md). All Meyer references contributed to length statistics, so this is not a blind evaluation.

[HistNorm](https://github.com/coastalcph/histnorm) development splits only. Anselm (CC BY-SA 3.0) has 45,996 nonblank rows and RIDGES (CC BY 3.0) 11,329 including punctuation. Preserve blank-line boundaries and join up to 128 consecutive aligned rows with one space on each side. No test data or normalization accuracy was used. German normalized spellings are a proxy for modern spelling, not a contemporary German corpus.

Custom BPE model (`ref-bpe.json`, generated locally) trained on 3,218,542 diplomatic units from all 190 MLU/RUB files of [ReF v1.0.2](https://zenodo.org/records/5793616) by Wegera, Solms, Demske and Dipper. This counts tok_dipl forms rather than parent token elements. The model uses a complete byte alphabet, 16,000 entries, minimum frequency 2, no normalization, no special tokens and 512-unit training chunks. Retain the archive’s [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) terms for this derivative. No evaluation file was explicitly used for BPE training. A later screen identified overlap between F310 and Anselm. See the [expanded card](../../data/expanded.md). Retrain after excluding held-out works for a formal generalization study.

## Reproduce from the repository root

Python 3.12.16 on CPU. Public Unsloth Llama and Gemma files were used because official downloads required authentication. ByT5 uses its exact one-unit-per-byte counting rule without model weights. mT5 uses native SentencePiece. [Download script](fetch.sh) lists all sources. [Input hashes](inputs.sha256) pin the tested files. The benchmark checks extracted Meyer pairs because web page metadata varies. If upstream files change, investigate before updating fingerprints.

```bash
uv venv /tmp/token-env --python 3.12
uv pip install --python /tmp/token-env/bin/python tokenizers==0.22.2 sentencepiece==0.2.3
bash course/tokenization/fetch.sh /tmp/token-inputs --train
RAYON_NUM_THREADS=5 /tmp/token-env/bin/python course/tokenization/train.py /tmp/token-inputs/ref.tar.gz course/tokenization/ref-bpe.json
/tmp/token-env/bin/python course/tokenization/benchmark.py /tmp/token-inputs
```

These commands reproduce the historical pilot including F310. Use the screened training file for new experiments.

## Bilingual pilot

We fitted fresh 16,000-entry byte BPE vocabularies on ReF plus 164 Meyer training pairs from Sword_Ch5, Dusack_Ch9 and Rapier_Part2. German uses the transcription once, German x2 repeats it twice, and Shared uses each transcription and English translation once in a single vocabulary. The repeat control matches the number of added texts, although byte counts differ. We measured 71 development pairs from Sword_Ch4, Dusack_Ch4 and Rapier_Ch4. Exact text overlap between training and development was checked separately per language for Meyer. Near duplicates and ReF overlap still need review. All development texts decoded exactly.

| Training mixture | ENHG tokens per word | English tokens per word | Combined full-text tokens |
|---|---:|---:|---:|
| ReF | 1.543 | 2.042 | 33,218 |
| ReF + German | 1.358 | 2.034 | 31,534 |
| ReF + German x2 | 1.302 | 2.025 | 31,009 |
| ReF + Shared | 1.357 | 1.435 | 26,128 |
| Gemma 3 reference | 1.528 | 1.030 | 23,687 |

Shared saves 21.3% over ReF and preserves nearly the same German token count as adding German once (12,003 versus 12,004). German x2 is best for source compression. Gemma has a different vocabulary budget. Full-text counts include punctuation and use the English reference as a stand-in for generated output. These measurements establish neither inference speed nor translation quality.

After fetching inputs with --train, regenerate [the measurements](bilingual.csv) from the repository root. The script keeps experimental tokenizers in memory.

```bash
RAYON_NUM_THREADS=5 /tmp/token-env/bin/python course/tokenization/bilingual.py /tmp/token-inputs /tmp/token-inputs/ref.tar.gz
```

Next compare balanced repetition of both sides against German-heavy mixtures at the same vocabulary size and training byte budget. Track fragmentation of training-defined fencing terms separately and check general ENHG development text for regressions.

For a pretrained BPE model, test [continued merge learning](https://aclanthology.org/2026.findings-eacl.341/) on historical German while preserving existing IDs. Ordinary German model fine-tuning leaves segmentation unchanged. For new tokens, initialize input and output rows from their original pieces and train them with bilingual examples. Compare with equal-data fine-tuning using the unchanged tokenizer, including English retention and translation chrF. See also [low-resource vocabulary expansion](https://aclanthology.org/2026.cl-1.9/). Reserve this model experiment for Phase 2.

## Continued BPE pilot

[Implementation](continued.py) · [Results](continued.csv). We started from the locally generated ReF 16k tokenizer and used only the 164 German training passages in the bilingual pilot. Within each byte-level pre-token, start with the existing segmentation. Append the most frequent adjacent pair with a new surface form, breaking ties lexicographically and requiring at least two occurrences. Merge left to right and recount. This is our implementation of continued merge learning. Each checkpoint passed original token ID checks, segmentation checks on training pieces and exact decoding checks on both development languages.

| Training | Vocabulary | German tokens | German words split | English tokens | Combined |
|---|---:|---:|---:|---:|---:|
| Original | 16,000 | 13,495 | 34.88% | 19,723 | 33,218 |
| Continued German | 16,250 | 11,350 | 18.06% | 19,509 | 30,859 |
| Continued German | 16,500 | 10,899 | 14.41% | 19,458 | 30,357 |
| Continued German | 17,000 | 10,527 | 11.15% | 19,438 | 29,965 |
| Fresh ReF | 17,000 | 13,355 | 33.74% | 19,705 | 33,060 |
| Fresh ReF + German | 17,000 | 11,927 | 23.21% | 19,506 | 31,433 |
| Fresh ReF + both languages | 17,000 | 11,900 | 23.23% | 14,018 | 25,918 |

The first 250 merges capture 72% of the German savings at 1,000. German development passages use 194, 316 and 460 distinct new IDs respectively. With 1,000 merges, isolated words with a leading space such as Dusacken (4 pieces), Oberhauw (3) and schneid (3) each become one token. Continued training dedicates all extra capacity to Meyer, whereas fresh training pools ReF and Meyer at their original frequencies. This comparison cannot isolate merge order from corpus weighting.

The same three development chapters and overlap caveats apply. These are compression measurements only. The tokenizer has no associated translation model. Reproduce after fetching inputs with --train.

```bash
RAYON_NUM_THREADS=5 /tmp/token-env/bin/python course/tokenization/continued.py /tmp/token-inputs /tmp/token-inputs/ref.tar.gz
```

## Bilingual continuation

[Script](combined.py) · [All nine results](combined.csv) · Local output `ref-meyer-joint-17k.json`

Start with ReF 16k and add 1,000 merges. Joint pools both sides of the 164 training pairs once each, with no language quotas. Staged runs learn from one language first and continue on the other with the remaining budget. For example, EN-first-750 uses 750 English merges then 250 German merges. Each run produces a single shared vocabulary. The same 71 development pairs were used throughout.

| Extension | German tokens | English tokens | Combined |
|---|---:|---:|---:|
| German only | 10,527 | 19,438 | 29,965 |
| English only | 13,369 | 11,477 | 24,846 |
| 500 German then 500 English | 10,894 | 12,458 | 23,352 |
| 250 German then 750 English | 11,330 | 11,860 | 23,190 |
| Joint | 11,055 | 12,065 | 23,120 |

Joint produced the lowest combined count, only 70 tokens (0.3%) ahead of the best staged run. It used 10.8% fewer tokens than fresh bilingual training at 17k. German-only continuation still minimizes source length. The combined measure weights each source and reference token equally. It does not measure translation quality or generation latency. The saved tokenizer preserves ReF IDs and requires compatible model embeddings. Review source redistribution terms before publishing the derived vocabulary.

```bash
/tmp/token-env/bin/python course/tokenization/combined.py /tmp/token-inputs
```
