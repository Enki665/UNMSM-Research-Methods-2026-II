# Reproducibility Audit v1.0

PhD in Deep Tech — UNMSM · Edgar Aldair Quispe Huaman

## 1. Audited paper

Magesh, V., Surani, F., Dahl, M., Suzgun, M., Manning, C. D., & Ho, D. E. (2025). Hallucination-free? Assessing the reliability of leading AI legal research tools. *Journal of Empirical Legal Studies, 22*(2), 216–242. https://doi.org/10.1111/jels.12413

**Why this paper:** it is the closest reference to my competence agent: the first preregistered evaluation of commercial legal research tools based on retrieval-augmented generation. It reports that each tool hallucinates in at least 17% of queries, and that the best-performing system answers 65% of queries accurately.

## 2. Threats to reproducibility

| # | Threat | Effect | Mitigation in my study |
|---|---|---|---|
| T1 | Closed commercial products that vendors keep updating | The same queries cannot be rerun on the same system | Open-weight models with fixed versions and hashes, served locally |
| T2 | Correctness judged by manual review | Results depend on the raters | Two blind raters and Cohen’s κ reported |
| T3 | Incomplete answers and refusals | Accuracy changes with how refusals are counted | Abstention is part of the design and reported as coverage |
| T4 | Transfer: US case law in English | Results may not hold for Peruvian administrative norms in Spanish | Benchmark built on Peruvian mining and enforcement norms |
| T5 | Time stamp of the law | Answers depend on the date the queries ran | Every norm stored with validity dates; queries evaluated at the date of the facts |

## 3. Good practices adopted from the paper

Preregistration, a released query set and a typology of hallucinations.

## 4. Replication plan

Rerun the paper’s protocol on open-weight local models with fixed versions, temperature 0 and 5 seeds, on questions about Peruvian norms, with two blind raters.

## 5. Best practices already applied in my own pipeline (run 001)

| Practice | Where |
|---|---|
| Frozen data snapshot with SHA-256 check; the run stops if the file changes | `05_Reproducible_ML_Pipeline/src/sinada_agent/data.py` |
| Single configuration file with the seed and every parameter | `configs/run_001.yaml` |
| Pinned library versions | `requirements.txt`, `results/run_001/manifest.json` |
| Repeated stratified cross-validation (5 × 5) with dispersion reported | `competence_cv_folds.csv` |
| Majority baseline reported next to the model | `competence_metrics.json` |
| Out-of-fold predictions only in the dry run (no leakage) | `run_pipeline.py` |
| Limitations stated next to the results | `05_Reproducible_ML_Pipeline/README.md` |
| Next step: preregister the analysis plan before the pilot | Protocol, section 8 |

## 6. Correction found while reproducing my own baseline

Re-running the baseline from scratch gave slightly different figures from an earlier exploratory analysis: closure of indirect mining complaints 23.5% (earlier 23.8%) and baseline closure balance 24.0% vs 22.8%, p = 0.78 (earlier 24.4% vs 23.3%, p = 0.81). The conclusions do not change. The figures from this pipeline are the ones to cite from now on.
