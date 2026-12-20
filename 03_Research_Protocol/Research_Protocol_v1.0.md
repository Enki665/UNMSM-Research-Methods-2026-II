# Research Protocol v1.0

PhD in Deep Tech — UNMSM · Edgar Aldair Quispe Huaman
Source document: *Proyecto de tesis doctoral* (UNMSM format, Spanish, RD 080-EPG-2010 structure).

## 1. Title

AI multi-agent system to improve the management of mining environmental complaints in Peru, 2026–2027.
*Sistema multiagente de inteligencia artificial para la mejora de la gestión de denuncias ambientales mineras en el Perú, 2026–2027.*

## 2. Problem

In SINADA, 1,932 mining complaints were registered between 2019 and 2024 (+64%). 84.6% involve an agency other than OEFA (53.9% indirect, 30.7% mixed). Among complaints with a recorded status, 23.5% of indirect ones were closed against 40.7% of direct ones. Competence depends on the mining stratum (large and medium mining: OEFA; small-scale and artisanal mining, including miners in formalization: regional governments; illegal mining: criminal prosecution), on the formalization status and on the affected component. Follow-up by OSPA is manual.

## 3. Research question and hypotheses

**RQ:** To what extent does an AI multi-agent system improve the management of mining environmental complaints in Peru, 2026–2027?

| Dimension | Hypothesis | Indicator |
|---|---|---|
| Identification of the competent agency | H1: the system raises the share of complaints assigned to the correct agency | % correct assignments; number of reassignments |
| Timeliness of attention | H2: the system reduces the days from registration to attention | days to transfer; days to first attention; % attended on time |
| Follow-up until closure | H3: the system raises the share of complaints closed | % closed; days to closure; days without activity |

## 4. Paradigm and method

Design Science governs; positivist experiments are the rigor cycle (see folders 01 and 02).

## 5. The artifact

An orchestrator coordinates four agents: **intake** (structures the complaint), **competence** (proposes the agency citing only norms in force on the date of the facts, or abstains), **attention** (priority, deadline and transfer letter) and **follow-up** (alerts and closure proposals, the OSPA role). Every proposal is approved by an OEFA or regional official. Open-weight models run on local servers, so data do not leave the agency. Evaluation follows FEDS: artificial first, naturalistic after (Venable et al., 2016).

## 6. Evaluation design

| Instrument | Measures | Design |
|---|---|---|
| Benchmark | The system alone | ≥ 500 historical complaints labelled by two blind experts (Cohen’s κ) |
| Standardized cases | Effect on officials’ decisions | Within-subject crossover: 50 officials (2 per regional government), 20 cases each, with and without the system, counterbalanced: ≈ 500 decisions per condition (150 needed to detect 25% → 40%, α = 0.05, power 0.80) |
| Stepped-wedge pilot | Effect on real management | 10 regional governments in 3 strata, order randomized within strata (Hemming et al., 2015) |

**Pilot schedule:** month 0 baseline for all; group 1 (3 governments) starts in month 1, group 2 (3) in month 2, group 3 (4) in month 3.

**Fallback:** if the order cannot be randomized, a quasi-experiment with a non-equivalent control group and interrupted time series on SINADA records (Shadish et al., 2002).

## 7. Sample

Ten regional governments selected by Fisher-Jenks natural breaks on the quarterly average of indirect mining complaints, 2019–2024 (break 1.67; Gini 0.418). Strata: Amazonía y selva alta (Madre de Dios, Puno, Cusco); Andes sur y centro (Apurímac, Arequipa, Junín, Lima Provincias); Andes norte (La Libertad, Áncash, Cajamarca). Balance: baseline closure 24.0% vs 22.8% (p = 0.78). Reproducible in `05_Reproducible_ML_Pipeline`.

## 8. Analysis

- Technical performance: accuracy, macro-F1, Recall@k and risk–coverage with bootstrap intervals; McNemar against a retriever without validity dates.
- H1: mixed-effects logistic regression (condition fixed; official and case random). In the pilot, the stepped-wedge model with period fixed effects and a random effect for government.
- H2: Cox survival model with frailty by government on time to attention; linear mixed model on log time.
- H3: mixed-effects logistic regression on closure; survival analysis of time to closure.
- α = 0.05, effect sizes with confidence intervals, analysis plan preregistered before the pilot.

## 9. Pilot result available today (run 001)

Competence agent v0 on structured open data: macro-F1 0.584 against 0.233 for the majority baseline; with a 0.7 abstention threshold it answers 40% of cases with 79% accuracy. It is weak on direct competence, which motivates the text and validity-aware retrieval components.

## 10. Ethics

Complainants anonymized (Law 29733); informed consent of officials; human approval of every proposal; Law 31814 on artificial intelligence and the CONCYTEC integrity code; approval by the competent ethics committee.

## References

- Hemming, K., Haines, T. P., Chilton, P. J., Girling, A. J., & Lilford, R. J. (2015). The stepped wedge cluster randomised trial: Rationale, design, analysis, and reporting. *BMJ, 350*, h391.
- Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference*. Houghton Mifflin.
- Venable, J., Pries-Heje, J., & Baskerville, R. (2016). FEDS: A framework for evaluation in design science research. *European Journal of Information Systems, 25*(1), 77–89.
