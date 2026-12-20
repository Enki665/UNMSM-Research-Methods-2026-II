"""Load and normalize the SINADA open-data snapshot."""
import hashlib
import unicodedata

import numpy as np
import pandas as pd

TEXT_COLUMNS = ["MEDIO DE RECEPCION", "DEPARTAMENTO", "PROVINCIA", "DISTRITO",
                "ACTIVIDAD ECONOMICA", "INDIRECTA/DIRECTA/MIXTA", "ESTADO"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def norm(value):
    """Upper case without accents; keeps missing values as NaN."""
    if pd.isna(value):
        return np.nan
    text = unicodedata.normalize("NFKD", str(value)).encode("ascii", "ignore").decode()
    return text.upper().strip()


def load(cfg):
    path, expected = cfg["data"]["path"], cfg["data"]["sha256"]
    digest = sha256(path)
    if digest != expected:
        raise ValueError(f"Data snapshot changed: sha256 {digest} != {expected}")
    df = pd.read_excel(path, sheet_name=cfg["data"]["sheet"])
    for col in TEXT_COLUMNS:
        df[col] = df[col].map(norm)
    df = df.rename(columns={"MEDIO DE RECEPCION": "MEDIO_RECEPCION",
                            "ACTIVIDAD ECONOMICA": "ACTIVIDAD",
                            "INDIRECTA/DIRECTA/MIXTA": "COMPETENCIA"})
    # The same channel appears with different spellings (e.g. WEB / Web).
    df["MEDIO_RECEPCION"] = df["MEDIO_RECEPCION"].replace({"CORREO": "E-MAIL"})
    df["year"] = df["FECHA DE REGISTRO"].dt.year
    df = df[df["year"].between(cfg["data"]["first_year"], cfg["data"]["last_year"])].copy()
    # Regional unit: Lima Metropolitana is split from the Lima regional government.
    lima = df["DEPARTAMENTO"].eq("LIMA")
    df["GORE"] = np.where(lima & df["PROVINCIA"].eq("LIMA"), "LIMA METROPOLITANA",
                          np.where(lima, "LIMA PROVINCIAS", df["DEPARTAMENTO"]))
    return df, digest
