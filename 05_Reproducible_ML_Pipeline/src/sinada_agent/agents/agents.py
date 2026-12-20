"""The four agents of the artifact (version 0).

Run 001 uses the open SINADA data, which has no complaint text, destination agency
or attention dates. So in this version:
- Intake structures the record fields (an LLM will read the complaint text later).
- Competence predicts the competence type (direct / indirect / mixed) from structured
  fields with a calibrated classifier and abstains below a confidence threshold.
  The RAG over norms with validity dates is plugged in when complaint texts arrive.
- Attention and Follow-up apply transparent rules; they are not evaluated in run 001.
No agent executes anything: every proposal waits for human validation.
"""
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ABSTAIN = "ABSTAIN"


class IntakeAgent:
    def __init__(self, components):
        self.components = components

    def run(self, row):
        return {
            "case_id": row["CODIGO SINADA"],
            "registered": row["FECHA DE REGISTRO"].date().isoformat(),
            "channel": row["MEDIO_RECEPCION"],
            "location": {"department": row["DEPARTAMENTO"], "province": row["PROVINCIA"],
                         "district": row["DISTRITO"]},
            "activity": row["ACTIVIDAD"],
            "components": [c for c in self.components if row.get(c, 0) == 1],
        }


class CompetenceAgent:
    def __init__(self, categorical, binary, numeric, seed):
        pre = ColumnTransformer([
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
            ("bin", "passthrough", binary),
            ("num", StandardScaler(), numeric),
        ])
        self.features = categorical + binary + numeric
        self.model = Pipeline([("pre", pre),
                               ("clf", LogisticRegression(max_iter=2000, random_state=seed))])

    def fit(self, X, y):
        self.model.fit(X[self.features], y)
        return self

    def predict_proba(self, X):
        return self.model.predict_proba(X[self.features])

    @property
    def classes_(self):
        return self.model.classes_

    @staticmethod
    def propose(proba, classes, threshold):
        """Selective prediction: the label, or ABSTAIN if confidence < threshold."""
        best = proba.argmax(axis=1)
        conf = proba.max(axis=1)
        return np.where(conf >= threshold, classes[best], ABSTAIN), conf


class AttentionAgent:
    def __init__(self, sensitive):
        self.sensitive = sensitive

    def run(self, intake):
        hit = [c for c in intake["components"] if c in self.sensitive]
        return {"priority": "HIGH" if hit else "NORMAL", "reason": hit,
                "deadline": None}  # filled from the complaint regulation in a later version


class FollowUpAgent:
    def __init__(self, stalled_after_days, snapshot_date):
        self.limit = stalled_after_days
        self.snapshot = pd.Timestamp(snapshot_date)

    def run(self, row):
        days = (self.snapshot - row["FECHA DE REGISTRO"]).days
        open_case = row["ESTADO"] == "EN SEGUIMIENTO"
        return {"status": row["ESTADO"], "days_open": days if open_case else None,
                "alert": bool(open_case and days > self.limit)}


@dataclass
class Orchestrator:
    intake: IntakeAgent
    attention: AttentionAgent
    followup: FollowUpAgent
    log: list = field(default_factory=list)

    def run(self, row, competence_label, confidence):
        case = self.intake.run(row)
        proposal = {
            **case,
            "competence_proposal": competence_label,
            "competence_confidence": round(float(confidence), 3),
            "attention": self.attention.run(case),
            "followup": self.followup.run(row),
            "validation": "PENDING_HUMAN_VALIDATION",
        }
        self.log.append(proposal)
        return proposal
