# Model Card — Competence agent v0 (run 001)

## Model details

- Multinomial logistic regression (scikit-learn 1.9.1) with one-hot department and reception channel, 14 binary affected-component flags and standardized year.
- Selective prediction: the agent proposes a competence type only if its top probability reaches a threshold; otherwise it abstains and the case goes to a specialist.
- Part of a four-agent system (intake, competence, attention, follow-up). No language model is used in v0.

## Intended use

Research prototype to propose the SINADA competence type (direct, indirect or mixed) of a mining complaint, always **pending human validation**. Not for automatic transfer of complaints.

## Training and evaluation data

SINADA open data (OEFA), mining complaints 2019–2024, n = 1,932 (53.9% indirect, 30.7% mixed, 15.4% direct). See the datasheet.

## Metrics (5-fold × 5 repeats)

| Metric | Agent v0 | Majority baseline |
|---|---|---|
| Accuracy | 0.662 (0.627–0.698) | 0.539 |
| Macro-F1 | 0.584 (0.549–0.622) | 0.233 |

With a 0.7 threshold the agent answers 40.2% of cases with 0.794 accuracy.

## Limitations

- Predicts the competence **type**, not the specific agency; the open data have no destination agency.
- No complaint text: weak on direct competence (60 of 232 recognised out of fold).
- Labels are SINADA’s own classification and may contain errors.
- Department is a feature, so performance may differ across regions; per-region error analysis is a next step.

## Ethical considerations

Every proposal requires approval by an official. The data contain no names or identity numbers. A wrong transfer delays the State’s response to an environmental harm, so abstention is preferred to a wrong proposal.
