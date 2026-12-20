# 05_Reproducible_ML_Pipeline

Reproducible pipeline of the multi-agent system on the **SINADA open-data snapshot** (OEFA): problem baseline, statistical selection of the pilot regional governments, evaluation of the competence agent and an end-to-end dry run of the four agents.

## What run 001 does

| Stage | Module | Output |
|---|---|---|
| 0. Data | `src/sinada_agent/data.py` | Loads the snapshot, checks its SHA-256, normalizes spellings, keeps 2019–2024 and splits Lima Metropolitana from the Lima regional government |
| 1. Baseline | `src/sinada_agent/baseline.py` | `baseline.json`: volume, competence shares, closure by competence, affected components, seasonality |
| 2. Pilot selection | `src/sinada_agent/selection.py` | `pilot_selection.json`: Fisher-Jenks breaks, Gini, selected governments and balance checks |
| 3. Competence agent v0 | `src/sinada_agent/agents/agents.py` | `competence_metrics.json`, `competence_cv_folds.csv`, `risk_coverage.csv` |
| 4. Dry run | `src/run_pipeline.py` | `dry_run_proposals.csv`: one proposal per mining complaint, all pending human validation |

## Scope of version 0 (read before citing the results)

The open data have **no complaint text, no destination agency and no attention dates**. So in run 001:

- The **competence agent** predicts the SINADA competence type (direct, indirect or mixed) from structured fields (department, reception channel, year and 14 affected components) with a multinomial logistic regression, and **abstains** below a confidence threshold. The RAG over norms with validity dates is connected when OEFA provides the complaint texts.
- The **intake** agent structures the record fields; the LLM reading of the complaint comes later.
- The **attention** and **follow-up** agents apply transparent rules (sensitive components; cases open for more than a configurable number of days). They are **not evaluated** in run 001.
- No language model is called in this run.

## Run 001 results

**Baseline (2019–2024):** 17,263 complaints, 1,932 about mining (+64% from 2019 to 2024). In mining, 53.9% are indirect, 30.7% mixed and 15.4% direct. Closure rate among complaints with a recorded status: 23.5% indirect, 36.6% mixed, 40.7% direct.

**Pilot selection (25 regional governments):** Fisher-Jenks break at 1.67 indirect mining complaints per quarter; Gini 0.418. Selected: Apurímac, Arequipa, La Libertad, Áncash, Cajamarca, Cusco, Lima Provincias, Madre de Dios, Puno and Junín. Quarters with zero complaints: 11.7% (selected) vs 53.9% (rest); Mann-Whitney p < 0.001. Baseline closure of indirect complaints: 24.0% vs 22.8%, χ² p = 0.78, so the selection does not favour better performers.

**Competence agent v0 (5-fold × 5 repeats, n = 1,932):**

| Metric | Agent v0 | Majority baseline |
|---|---|---|
| Accuracy | 0.662 (0.627–0.698) | 0.539 |
| Macro-F1 | 0.584 (0.549–0.622) | 0.233 |

| Abstention threshold | Coverage | Accuracy on answered cases |
|---|---|---|
| 0.0 | 100% | 0.662 |
| 0.5 | 87.8% | 0.689 |
| 0.6 | 63.2% | 0.743 |
| 0.7 | 40.2% | 0.794 |
| 0.8 | 19.5% | 0.864 |

The agent beats the majority baseline, and abstention trades coverage for accuracy as designed. But structured fields alone are weak on **direct** competence (60 of 232 recognised in the out-of-fold matrix): the competence decision needs the complaint text and the norms in force, which is exactly what the RAG component adds. This is the reference point the next design cycle must beat.

![Run 001](results/run_001/run_001_figures.png)

## How to reproduce

```bash
cd 05_Reproducible_ML_Pipeline
pip install -r requirements.txt
python src/run_pipeline.py --config configs/run_001.yaml
```

The run fails on purpose if the data file changes (SHA-256 check). Seed, library versions and commit are written to `results/run_001/manifest.json`.

## Data

`data/raw/Denuncias_SINADA.xlsx`: public SINADA dataset published by OEFA on the Plataforma Nacional de Datos Abiertos, snapshot from 17 Jan 2019 to 28 Feb 2025 (17,823 records; the 560 records of 2025 have no attributes). It contains no names or identity numbers. See the datasheet in `07_ModelCard_Datasheet_Scorecard`.
