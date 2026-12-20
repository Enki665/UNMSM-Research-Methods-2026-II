"""Phase 0 — baseline indicators of the problem, from open data."""
import pandas as pd


def closure_rate(df):
    """Share of CERRADA among complaints with a recorded status."""
    known = df[df["ESTADO"].notna()]
    return known["ESTADO"].eq("CERRADA").mean()


def baseline(df, cfg):
    sector = df[df["ACTIVIDAD"].eq(cfg["data"]["sector"])]
    by_year = sector.groupby("year").size()
    comp = ["AGUA", "EFLUENTES", "SUELO"]
    return {
        "complaints_total": int(len(df)),
        "complaints_mining": int(len(sector)),
        "mining_share": round(len(sector) / len(df), 4),
        "mining_by_year": {int(k): int(v) for k, v in by_year.items()},
        "mining_growth_first_last_year": round(by_year.iloc[-1] / by_year.iloc[0] - 1, 4),
        "mining_competence_share": sector["COMPETENCIA"].value_counts(normalize=True).round(4).to_dict(),
        "all_competence_share": df["COMPETENCIA"].value_counts(normalize=True).round(4).to_dict(),
        "mining_closure_by_competence": {k: round(closure_rate(g), 4)
                                         for k, g in sector.groupby("COMPETENCIA")},
        "components_mining": sector[comp].mean().round(4).to_dict(),
        "components_all": df[comp].mean().round(4).to_dict(),
        "mining_by_month": {int(k): int(v) for k, v in
                            sector["FECHA DE REGISTRO"].dt.month.value_counts().sort_index().items()},
    }
