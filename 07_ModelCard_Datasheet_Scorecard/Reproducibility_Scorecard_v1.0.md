# Reproducibility and Responsible-AI Scorecard v1.0

Status after run 001. ✓ done · ◐ partial · ✗ not yet.

| Item | Status | Evidence |
|---|---|---|
| Code public and runnable with one command | ✓ | `python src/run_pipeline.py --config configs/run_001.yaml` |
| Data available and fingerprinted | ✓ | Open SINADA snapshot in the repository, SHA-256 checked at load |
| Seed and parameters in one config | ✓ | `configs/run_001.yaml` |
| Library versions pinned and logged | ✓ | `requirements.txt`, `manifest.json` |
| Variability reported (repeated CV) | ✓ | 5 × 5 CV, mean, SD and 2.5–97.5 percentiles |
| Baseline model reported | ✓ | Majority baseline |
| Limitations stated next to results | ✓ | Pipeline README, model card |
| Analysis plan preregistered | ✗ | Before the pilot |
| Full artifact evaluated (text, RAG, agents) | ✗ | Requires OEFA data |
| Human validation built in | ✓ | Every proposal is `PENDING_HUMAN_VALIDATION` |
| Abstention when uncertain | ✓ | Risk–coverage reported |
| Personal data protected | ✓ | No personal data in the snapshot; Law 29733 applies to OEFA data |
| Fairness across regions analysed | ◐ | Region is a feature; per-region error analysis pending |
| Ethics committee approval | ✗ | Before the standardized-case experiment |
