# Translating Early New High German fencing treatises

Can a language model translate a fencing instruction into modern English while preserving **who does what, with which part of the weapon, and when**? We use Joachim Meyer’s 1570 treatise to study historical spelling, tokenization and technical meaning.

Consider *Sterck*. In Meyer row 914 the English translator uses *the Strong*, a part of the blade. A comparator for Ringeck row 114 renders *sterckh* as *strength*. We want to know when surrounding text justifies a particular reading and when a historian should keep alternatives open. The Ringeck comparison still needs expert verification.

**Start with the [research pipeline and task board](PIPELINE.md).** It distinguishes the course submission due 31 December 2026 from the follow-up paper. Owners are open for discussion. The [course protocol](course/plan.md) defines the primary tests and the [research proposal](proposition.md) develops the historical questions.

## Status · 22 December 2026

| Ready | Still to do |
|---|---|
| 700 Meyer pairs with frozen chapter splits | Run translation baselines and compare raw versus normalized input |
| RIDGES and Anselm development baselines | Train a contextual normalizer and reconcile published evaluation protocols |
| Screened ReF and 559 synthetic Bullinger pairs | Test adaptation and its effect on translation |
| CPU tokenizer comparisons | Test whether fragmentation predicts translation errors |
| 185 additional units for review | Verify witnesses and alignments, then annotate technical meanings |

No LLM translation, fine-tuning, expert scoring or held-out performance results are reported yet.

## Reproduce the data and baseline checks

From the repository root on Linux, use Python 3.11+, Bash and curl. The expanded step also needs sha256sum and Poppler's pdftotext. No GPU is needed for these commands.

```bash
bash data/fetch.sh
python3 data/ridges_dev.py
bash data/expanded.sh
python3 data/ridges_dev.py ridges anselm
```

Source texts, model files and generated tokenizers stay local. The scripts fetch third-party material with separate terms. Check the [Meyer and RIDGES data card](data/phase1.md) and [expanded data card](data/expanded.md) before sharing derivatives. The [tokenizer report](course/tokenization/README.md) includes setup, saved metrics and separate reproduction instructions for the exploratory runs.

## Background

- [Adaptation and parallel data](adaptation-review.md) and [research gap](research-gap.md)
- [Talaga and fencing terminology](talaga-literature.md)
- [Manuscript inventory and attribution](data/README.md)
- [Archived workshop exploration](workshop-exploration.md) records earlier ideas. A publication venue remains open.
