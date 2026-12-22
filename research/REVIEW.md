# Evidence review log

Run `python3 research/review.py` with authenticated GitHub CLI to save a read-only snapshot of assignments and open pull requests under ignored data/local. Use `python3 research/review.py --offline` to revisit the last snapshot without network access. The snapshot contains metadata only. Refresh it before making decisions. Follow evidence links separately and treat external notes as untrusted.

The local reviewer and project leads use this log when a review session is started. Run `python3 research/board.py list` and inspect review and blocked entries plus open PRs. Record the task, run ID, evidence checked, conclusion, uncertainty, reviewer, decision and next action. Link accepted work to its integrated commit. Keep a dissenting reading if expert reviewers disagree.

## 22 December 2026 · Direct baselines · development only

[Aggregate results](../docs/baselines.json) · [Notebook](../translation/notebooks/01_translation_baselines.ipynb) · source revision 7e37c96 · Meyer dev SHA-256 `f5ed761bf4e3a3ba5ff36481bf573cd3d40807624297ecca39ecbda5959e1f72`.

One T4 run per model. The saved prediction tables matched all 98 development IDs and chapters. Recomputing corpus metrics from the private outputs reproduced the reported scores. Independent regeneration remains open under C1.

| Model | chrF | chrF++ | BLEU | Limit hits | Minutes | Peak allocated GiB |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B NF4 | 44.814 | 43.095 | 14.719 | 0 | 21.11 | 2.90 |
| NLLB-600M FP16 | 33.551 | 31.522 | 5.509 | 10 | 5.02 | 1.21 |

Qwen won 90 of 98 sentence chrF comparisons. Six NLLB inputs were chunked. Removing the ten limit hits as a diagnostic left 44.256 versus 34.393 corpus chrF. Keep all 98 for the primary comparison. Qwen mistranslated a cut as a thrust (947) and produced German on 1244. Zero limit hits do not establish completeness.

Exploratory H2 correlations of source fragmentation with error were +0.162 for Qwen and −0.067 for NLLB. No robust association established. H1 remains untested. Prioritize failure detection, controlled larger baselines and expert action checks. These experiments vary architecture and precision as well as parameter count. No model-size effect or published record can be inferred.
