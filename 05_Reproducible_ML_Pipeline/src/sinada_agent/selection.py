"""Selection of the regional governments for the stepped-wedge pilot."""
from itertools import combinations

import numpy as np
import pandas as pd
from scipy import stats


def jenks_breaks(values, k):
    """Exact Fisher-Jenks natural breaks (small n): upper bound of each class but the last."""
    v = np.sort(np.asarray(values, dtype=float))
    n, best = len(v), None
    for cuts in combinations(range(1, n), k - 1):
        idx = (0, *cuts, n)
        ssd = sum(((v[idx[i]:idx[i + 1]] - v[idx[i]:idx[i + 1]].mean()) ** 2).sum() for i in range(k))
        if best is None or ssd < best[0]:
            best = (ssd, [float(v[idx[i + 1] - 1]) for i in range(k - 1)])
    return best[1]


def gini(values):
    x = np.sort(np.asarray(values, dtype=float))
    n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum()))


def select(df, cfg):
    s = cfg["selection"]
    sector = df[df["ACTIVIDAD"].eq(cfg["data"]["sector"])].copy()
    units = sorted(set(sector["GORE"]) - set(s["exclude_units"]))
    vol = sector[sector["COMPETENCIA"].eq(s["competence_for_volume"])].copy()
    vol["quarter"] = vol["FECHA DE REGISTRO"].dt.to_period("Q")
    quarters = pd.period_range(s["first_quarter"], s["last_quarter"], freq="Q")
    table = (vol.groupby(["GORE", "quarter"]).size().unstack(fill_value=0)
             .reindex(index=units, columns=quarters, fill_value=0))
    avg = table.mean(axis=1).sort_values(ascending=False)
    breaks = jenks_breaks(avg.values, s["jenks_classes"])
    selected = avg[avg > breaks[-1]].index.tolist()
    rest = [u for u in units if u not in selected]

    # Balance check: baseline closure of transferred complaints, selected vs rest.
    known = vol[vol["ESTADO"].notna() & vol["GORE"].isin(units)].assign(
        selected=lambda d: d["GORE"].isin(selected),
        closed=lambda d: d["ESTADO"].eq("CERRADA"))
    ct = pd.crosstab(known["selected"], known["closed"])
    return {
        "units": len(units),
        "quarterly_average": avg.round(3).to_dict(),
        "jenks_breaks": [round(b, 3) for b in breaks],
        "gini": round(gini(avg.values), 3),
        "selected": selected,
        "zero_quarter_share_selected": round(float((table.loc[selected] == 0).values.mean()), 3),
        "zero_quarter_share_rest": round(float((table.loc[rest] == 0).values.mean()), 3),
        "mann_whitney_p": float(stats.mannwhitneyu(avg[selected], avg[rest]).pvalue),
        "closure_selected": round(float(known.loc[known.selected, "closed"].mean()), 4),
        "closure_rest": round(float(known.loc[~known.selected, "closed"].mean()), 4),
        "closure_chi2_p": round(float(stats.chi2_contingency(ct)[1]), 3),
    }
