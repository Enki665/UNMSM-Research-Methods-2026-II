"""Run the full pipeline: baseline, pilot selection, competence agent evaluation and
an end-to-end dry run of the four agents on every mining complaint.

Usage (from 05_Reproducible_ML_Pipeline/):
    python src/run_pipeline.py --config configs/run_001.yaml
"""
import argparse
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import sklearn
import yaml
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import RepeatedStratifiedKFold

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent))
from sinada_agent.agents.agents import (ABSTAIN, AttentionAgent, CompetenceAgent,  # noqa: E402
                                        FollowUpAgent, IntakeAgent, Orchestrator)
from sinada_agent.baseline import baseline  # noqa: E402
from sinada_agent.data import load  # noqa: E402
from sinada_agent.selection import select  # noqa: E402


def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        return None


def evaluate_competence(mining, cfg):
    c = cfg["competence_agent"]
    data = mining[mining["COMPETENCIA"].notna()].reset_index(drop=True)
    X, y = data, data["COMPETENCIA"].to_numpy()
    cv = RepeatedStratifiedKFold(n_splits=c["cv_folds"], n_repeats=c["cv_repeats"],
                                 random_state=cfg["seed"])
    folds, rc_rows = [], []
    oof_label = np.empty(len(data), dtype=object)
    oof_conf = np.zeros(len(data))
    for i, (tr, te) in enumerate(cv.split(X, y)):
        repeat, fold = divmod(i, c["cv_folds"])
        agent = CompetenceAgent(c["features_categorical"], c["features_binary"],
                                c["features_numeric"], cfg["seed"]).fit(X.iloc[tr], y[tr])
        proba = agent.predict_proba(X.iloc[te])
        pred = agent.classes_[proba.argmax(axis=1)]
        dummy = DummyClassifier(strategy="most_frequent").fit(X.iloc[tr], y[tr])
        dpred = dummy.predict(X.iloc[te])
        folds.append({"repeat": repeat, "fold": fold,
                      "accuracy": accuracy_score(y[te], pred),
                      "macro_f1": f1_score(y[te], pred, average="macro"),
                      "majority_accuracy": accuracy_score(y[te], dpred),
                      "majority_macro_f1": f1_score(y[te], dpred, average="macro")})
        for t in c["abstention_thresholds"]:
            labels, conf = CompetenceAgent.propose(proba, agent.classes_, t)
            kept = labels != ABSTAIN
            rc_rows.append({"repeat": repeat, "fold": fold, "threshold": t,
                            "coverage": kept.mean(),
                            "selective_accuracy": (labels[kept] == y[te][kept]).mean() if kept.any() else np.nan})
        if repeat == 0:  # out-of-fold proposals for the dry run (no leakage)
            labels, conf = CompetenceAgent.propose(proba, agent.classes_, c["dry_run_threshold"])
            oof_label[te], oof_conf[te] = labels, conf
    folds = pd.DataFrame(folds)
    rc = pd.DataFrame(rc_rows)
    oof_pred = np.where(oof_label == ABSTAIN, None, oof_label)
    kept = oof_pred != None  # noqa: E711
    cm = confusion_matrix(y[kept], oof_pred[kept].astype(str), labels=sorted(set(y)))
    return data, folds, rc, oof_label, oof_conf, cm


def summarize(series):
    lo, hi = np.percentile(series, [2.5, 97.5])
    return {"mean": round(float(series.mean()), 4), "sd": round(float(series.std()), 4),
            "p2.5": round(float(lo), 4), "p97.5": round(float(hi), 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    args = ap.parse_args()
    cfg = yaml.safe_load(open(args.config))
    out = Path("results") / cfg["experiment"]
    out.mkdir(parents=True, exist_ok=True)

    df, digest = load(cfg)
    base = baseline(df, cfg)
    sel = select(df, cfg)
    mining = df[df["ACTIVIDAD"].eq(cfg["data"]["sector"])]
    data, folds, rc, oof_label, oof_conf, cm = evaluate_competence(mining, cfg)

    # End-to-end dry run of the orchestrator on every mining complaint with a label.
    orch = Orchestrator(IntakeAgent(cfg["competence_agent"]["features_binary"]),
                        AttentionAgent(cfg["attention_agent"]["sensitive_components"]),
                        FollowUpAgent(cfg["followup_agent"]["stalled_after_days"],
                                      cfg["data"]["snapshot_date"]))
    rows = []
    for i, row in data.iterrows():
        p = orch.run(row, oof_label[i], oof_conf[i])
        rows.append({"case_id": p["case_id"], "registered": p["registered"],
                     "gore": row["GORE"], "competence_true": row["COMPETENCIA"],
                     "competence_proposal": p["competence_proposal"],
                     "confidence": p["competence_confidence"],
                     "priority": p["attention"]["priority"],
                     "followup_alert": p["followup"]["alert"],
                     "validation": p["validation"]})
    proposals = pd.DataFrame(rows)

    rc_sum = (rc.groupby("threshold")[["coverage", "selective_accuracy"]].mean().round(4)
              .reset_index())
    metrics = {
        "competence_agent_v0": {
            "n_labelled": int(len(data)),
            "class_share": data["COMPETENCIA"].value_counts(normalize=True).round(4).to_dict(),
            "accuracy": summarize(folds["accuracy"]),
            "macro_f1": summarize(folds["macro_f1"]),
            "majority_baseline_accuracy": summarize(folds["majority_accuracy"]),
            "majority_baseline_macro_f1": summarize(folds["majority_macro_f1"]),
            "risk_coverage": rc_sum.to_dict(orient="records"),
            "confusion_matrix_oof_repeat0_threshold": {
                "labels": sorted(set(data["COMPETENCIA"])), "matrix": cm.tolist()},
        },
        "dry_run": {
            "cases": int(len(proposals)),
            "abstentions": int((proposals["competence_proposal"] == ABSTAIN).sum()),
            "high_priority": int((proposals["priority"] == "HIGH").sum()),
            "followup_alerts": int(proposals["followup_alert"].sum()),
            "all_pending_human_validation": bool((proposals["validation"] == "PENDING_HUMAN_VALIDATION").all()),
        },
    }
    manifest = {
        "experiment": cfg["experiment"],
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "data_sha256": digest, "seed": cfg["seed"], "git_commit": git_commit(),
        "python": platform.python_version(), "numpy": np.__version__, "pandas": pd.__version__,
        "scikit_learn": sklearn.__version__,
    }

    json.dump(base, open(out / "baseline.json", "w"), indent=2, ensure_ascii=False)
    json.dump(sel, open(out / "pilot_selection.json", "w"), indent=2, ensure_ascii=False)
    json.dump(metrics, open(out / "competence_metrics.json", "w"), indent=2, ensure_ascii=False)
    json.dump(manifest, open(out / "manifest.json", "w"), indent=2)
    folds.round(4).to_csv(out / "competence_cv_folds.csv", index=False)
    rc_sum.to_csv(out / "risk_coverage.csv", index=False)
    proposals.to_csv(out / "dry_run_proposals.csv", index=False)

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    avg = pd.Series(sel["quarterly_average"]).sort_values()
    colors = ["#1F7A64" if g in sel["selected"] else "#B4B2A9" for g in avg.index]
    ax[0].barh(avg.index, avg.values, color=colors)
    ax[0].axvline(sel["jenks_breaks"][-1], color="#14213D", ls="--", lw=1)
    ax[0].set_title("Indirect mining complaints per quarter, 2019–2024\n(green = selected, dashed = Jenks break)", fontsize=10)
    ax[0].tick_params(labelsize=7)
    ax[1].plot(rc_sum["coverage"], rc_sum["selective_accuracy"], marker="o", color="#1F7A64")
    for _, r in rc_sum.iterrows():
        ax[1].annotate(f"t={r['threshold']}", (r["coverage"], r["selective_accuracy"]),
                       textcoords="offset points", xytext=(4, 4), fontsize=8)
    ax[1].axhline(metrics["competence_agent_v0"]["majority_baseline_accuracy"]["mean"],
                  color="#9A3B2E", ls=":", lw=1, label="majority baseline")
    ax[1].set_xlabel("Coverage (share of cases the agent answers)")
    ax[1].set_ylabel("Accuracy on answered cases")
    ax[1].set_title("Competence agent v0: risk–coverage (5×5 CV)", fontsize=10)
    ax[1].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "run_001_figures.png", dpi=150)
    print(json.dumps({"baseline": {k: base[k] for k in ["complaints_total", "complaints_mining"]},
                      "selected": sel["selected"], "competence": metrics["competence_agent_v0"]["macro_f1"],
                      "dry_run": metrics["dry_run"]}, indent=2))


if __name__ == "__main__":
    main()
