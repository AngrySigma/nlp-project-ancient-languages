# Research pipeline and task board

Status on 22 December 2026 · [Course protocol](course/plan.md) · [Paper proposal](proposition.md) · [Data cards](data/phase1.md) and [additional sources](data/expanded.md)

**Main question.** Can historical language adaptation improve modern English translations of Early New High German (ENHG) fencing instructions and help distinguish textually supported interpretations from plausible reconstructions?

## First meeting

Agree on the primary model and GPU budget, who can assess historical German and fencing terminology, and which two people will review ambiguous cases. Claim work by replacing “Open” in the owner column with a GitHub handle. The suggested roles describe expertise. No assignments have been made. Use task IDs in issues, branches and pull requests.

| ID | Owner | Suggested role | Deliverable and completion check | Depends on |
|---|---|---|---|---|
| C1 | Open | NLP | Run direct translation on Meyer dev. Save settings, predictions, runtime and a count of incomplete outputs | Ready |
| C2 | Open | NLP | Verify published RIDGES scoring and reproduce a competitor. Train and select a contextual normalizer on dev | Ready |
| C3 | Open | Fencing researcher | Pilot an annotation guide on dev including actor, movement, timing, possible readings and uncertainty. Select 20–30 test IDs by source before scoring | Ready |
| C4 | Open | Evaluation | Implement paired chrF, BLEU, fragmentation and uncertainty estimates. Verify on toy predictions and dev | Ready |
| C5 | Open | NLP | Freeze the model and prompts. Run paired raw and normalized translations once on the same held-out passages | C1, C2, C3, C4 |
| C6 | Open | Both | Blind the outputs, review errors, report null results and reproduce tables. Submit the PDF and GitHub URL | C5 |
| P1 | Open | Historical linguistics | Verify Danzig, Ringeck and general prose against exact editions. Deliver eligibility decisions and independent references | Can start in parallel |
| P2 | Open | NLP | Run controlled adaptation and retrieval experiments with a fixed comparison budget | C1, C4 |
| P3 | Open | Both | Adjudicate multiple readings, evaluate transfer and write the paper | P1, P2 |

## What is already done

- **Meyer.** 484 train, 98 dev and 118 test passages across three weapons. [Frozen IDs](data/meyer-splits.csv) preserve earlier tokenizer partitions. Thirty train/dev pairs received an excerpt-level alignment check. Test English is stored separately. Earlier descriptive tokenizer counts used the whole book.
- **Normalization.** RIDGES has 71,567 usable pairs and Anselm has 325,932. [Baseline code](data/ridges_dev.py) gives development word accuracy of 46.597% and 82.408% for RIDGES identity and dictionary, and 30.163% and 83.409% for Anselm. Three malformed RIDGES records were excluded. Reconcile this with any published score.
- **Adaptation material.** Screened ReF contains 189 documents and 3,212,354 diplomatic units. [F310 overlaps Anselm](data/excluded-overlaps.csv). Potsdam’s 26 IDs duplicate existing works. Bullinger adds 559 German letters with unverified GPT-4o English translations, training only.
- **Tokenization.** In the [71-passage pilot](course/tokenization/combined.csv), joint bilingual continuation used 23,120 combined tokens versus 33,218 for the original 16k ReF BPE. The pilot used 164 training pairs. The original vocabulary saw F310. A screened 16k base was rebuilt locally. Rebuild any extensions used for formal Anselm comparisons. Translation gains remain unknown.
- **Review pool.** 119 Pseudo-Peter von Danzig and 16 Ringeck passages use composite English comparators. Luther contributes 38 facing-page pairs and the Twelve Articles contribute 12 article pairs across editions. All 185 units stay out of scoring and retrieval until reviewed.

## Phase 1 · Course submission by 31 December 2026

Start with C1–C4 in parallel. Use the same frozen passage IDs for every paired comparison. Keep English test references out of prompts and all development decisions.

1. **Establish translation baselines.** Start on development data with native tokenizers. Candidates are Gemma 3 4B, Qwen3 4B or 8B, and NLLB-200 distilled 600M using German as the source language proxy. Choose a primary system within the measured budget. Record checkpoint revision, quantization, prompt, context, decoding, failures and runtime.
2. **Benchmark spelling normalization.** Compare identity, training dictionary and a contextual system on RIDGES using exact word accuracy and mean word CER. Use Anselm as a second check. Verify the strongest published result on the same task and split before making a SOTA claim. The course bonus remains uncertain.
3. **H1 · Does spelling normalization improve translation?** Translate each Meyer passage raw and automatically normalized with the same model and direct prompt. Primary effect is normalized minus raw corpus chrF. Report sacreBLEU, chapter uncertainty and examples where changing spelling alters the technique.
4. **H2 · Does fragmentation predict error?** Reuse the raw translations. Correlate each model’s source split-word rate with 100 minus sentence chrF using Spearman within model. Check length, weapon and unseen vocabulary. Compare with blinded human errors when available. This estimates association.
5. **If capacity remains**, compare fixed examples, word BM25 and character retrieval with and without training-derived term context. Keep budgets equal and retrieval confined to training. Defer these extensions before cutting paired evaluation or submission checks.
6. **Deliver** a reproducible repository, methods and related-work tables, anonymized error examples where allowed, and a PDF in the [course template](https://www.overleaf.com/read/vyqdnhjfjnwh). Preserve a tagged course snapshot.

## Phase 2 · Paper

Use the course snapshot as the starting point. Select a venue after checking its historical scope. A held-out Meyer chapter tests transfer within one book. A different witness of the same verse can still repeat its content.

| Research question | Controlled comparison | Evidence to collect |
|---|---|---|
| RQ1. Does general ENHG learning transfer? | Base model versus continued pretraining on screened ReF | Verified unseen works, with fencing and general prose reported separately |
| RQ2. Does general adaptation add value after domain tuning? | Cross ReF pretraining on/off with identical Meyer supervised tuning on/off | Four conditions, matched evaluation and training budgets within comparisons |
| RQ3. Can retrieval clarify ambiguous technical meanings? | Direct versus retrieved parallels, spelling-only versus term-aware retrieval | Accepted readings, cited passages, actor and action errors, unsupported inferences and justified abstention |

Group shared verses, near duplicates and manuscript families before evaluation. Keep related passages out of training and retrieval for transfer tests. Record source and witness separately from uncertain authorship. Start with *Sterck*, *Winden* and *Ochs*. Have reviewers independently record the source span, literal reading, acceptable alternatives, evidence and confidence. Preserve disagreement before adjudication. Compare reference metrics with expert decisions.

## Additional research questions

These experiments are optional for the course. Move unfinished work into Phase 2.

| Question | Experiment | Main safeguard |
|---|---|---|
| H3. Can tokenizer adaptation improve translation? | Compare native-tokenizer LoRA tuning with continued bilingual BPE, new embedding and output rows, and LoRA | Keep model, data and training budget matched. Track English retention and translation quality separately from compression |
| H4. Do synthetic letters help fencing translation? | Compare Meyer-only tuning with Bullinger followed by Meyer and an equal-budget Meyer replay control | Keep generated English out of evaluation. Review reuse terms and sample translation errors |
| H5. Do ReF linguistic boundaries help? | Compare diplomatic UTF, linguistic UTF, ASCII, mixed layers and bilingual continuation. Explore boundary-constrained BPE | Match vocabulary sizes and screened works. Separate punctuation from joining and splitting. Confirm effects with translation chrF |

The largest remaining uncertainties are published benchmark comparability, available compute, and the number of independent expert-verified passages. Record a decision on each before expanding the model grid.
