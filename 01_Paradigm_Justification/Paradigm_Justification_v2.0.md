# Paradigm Justification (v2.0)

PhD in Deep Tech — UNMSM · Edgar Aldair Quispe Huaman

**Thesis:** AI multi-agent system to improve the management of mining environmental complaints in Peru, 2026–2027.

> v2.0 replaces v1.0 (digital twin for underground mining equipment, archived in `archive/2026-10_digital_twin/`). The topic changed in December 2026 because the Erasmus+ doctoral stay at the University of Murcia requires this research line.

## 1. Research problem

Peru’s National Environmental Complaints Service (SINADA, run by OEFA) received 1,932 mining complaints between 2019 and 2024. In 84.6% of them the competent agency is not OEFA (indirect or mixed competence), and only 23.5% of indirect complaints with a recorded status were closed, against 40.7% of those OEFA handles directly. The problem is administrative: identifying the competent agency, attending on time and following each case until closure.

## 2. Governing paradigm: Design Science

My contribution is an **artifact**: a multi-agent system (intake, competence, attention and follow-up agents) with a retrieval component that only uses the norms in force on the date of the facts, calibrated abstention and mandatory human validation (Hevner et al., 2004; Peffers et al., 2007). Knowledge is produced by building the artifact and evaluating its utility.

**Positivist experimentation is the rigor cycle, not the contribution.** The benchmark, the standardized-case experiment and the stepped-wedge pilot produce the evidence of utility.

## 3. Rejected paradigms

- **Interpretivism.** My question is whether complaints reach the right agency faster and are closed more often: measurable outcomes, not the meaning officials give to complaints.
- **Mixed methods.** A qualitative strand (for example, interviews about adoption) would be appended to the design, not integrated into the answer to the research question.

## 4. Contribution type

**Improvement** (Gregor & Hevner, 2013): a new solution for a known problem. Complaint routing and follow-up are known problems in public administration; the new solution is the combination of agents, validity-aware retrieval and selective prediction under human control.

## 5. Open tension

Data access. The open data have no complaint text or destination agency, so the competence agent v0 works with structured fields only (see `05_Reproducible_ML_Pipeline`). Full evaluation depends on the data request to OEFA presented by the Graduate Unit of FISI.

## References

- Gregor, S., & Hevner, A. R. (2013). Positioning and presenting design science research for maximum impact. *MIS Quarterly, 37*(2), 337–355.
- Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly, 28*(1), 75–105.
- Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77.
