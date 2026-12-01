"""Baseline the as-is intake process and size the to-be improvement.

Outputs (all written by this script, numbers quoted in the README come from here):
  output/metrics.json            headline metrics
  output/intake_analysis.xlsx    summary, by-channel, by-priority, sensitivity and data tabs
  docs/assets/*.png              charts used in the README
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from business_rules import SLA_HOURS, assign_priority  # noqa: E402
from generate_data import generate  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
ASSETS = ROOT / "docs" / "assets"

# Assumptions (documented as A-01..A-03 in docs/07_raid_log.md)
TOBE_TRIAGE_HOURS = 0.1        # A-01: rules route a complete form in ~6 minutes
TOBE_REROUTE_HOURS = 7.5       # A-03: same average re-route delay as today (midpoint of 3-12h)


def asis(df: pd.DataFrame) -> pd.DataFrame:
    """First-response time and SLA result under today's manual triage."""
    out = df.copy()
    out["first_response_hours"] = out.asis_triage_hours + out.asis_reroute_hours + out.team_wait_hours
    out["misrouted"] = out.asis_misrouted
    out["sla_hours"] = out.true_priority.map(SLA_HOURS)
    out["breached"] = out.first_response_hours > out.sla_hours
    return out


def tobe(df: pd.DataFrame, wrong_type_rate: float | None = None, seed: int = 7) -> pd.DataFrame:
    """First-response time under the to-be rules (BR-01..BR-04).

    wrong_type_rate overrides assumption A-02 for sensitivity testing.
    """
    out = df.copy()
    if wrong_type_rate is None:
        wrong = out.tobe_wrong_type_selected.to_numpy()
    else:
        wrong = np.random.default_rng(seed).random(len(out)) < wrong_type_rate
    detected = [assign_priority(d, p) for d, p in zip(out.description, out.customer_priority)]
    out["assigned_priority"] = detected
    out["misrouted"] = wrong
    out["first_response_hours"] = TOBE_TRIAGE_HOURS + np.where(wrong, TOBE_REROUTE_HOURS, 0) + out.team_wait_hours
    out["sla_hours"] = out.true_priority.map(SLA_HOURS)
    out["breached"] = out.first_response_hours > out.sla_hours
    return out


def summarize(a: pd.DataFrame, b: pd.DataFrame) -> dict:
    """Headline metrics comparing as-is (a) and to-be (b)."""
    emerg = a.true_priority == "Emergency"
    understated = emerg & (a.customer_priority != "Emergency")
    return {
        "requests": int(len(a)),
        "asis_breach_rate": round(a.breached.mean(), 4),
        "tobe_breach_rate": round(b.breached.mean(), 4),
        "asis_misroute_rate": round(a.misrouted.mean(), 4),
        "tobe_misroute_rate": round(b.misrouted.mean(), 4),
        "asis_median_first_response_h": round(a.first_response_hours.median(), 2),
        "tobe_median_first_response_h": round(b.first_response_hours.median(), 2),
        "asis_emergency_breach_rate": round(a[emerg].breached.mean(), 4),
        "tobe_emergency_breach_rate": round(b[emerg].breached.mean(), 4),
        "understated_emergencies": int(understated.sum()),
        "understated_emergencies_caught": int((b[understated].assigned_priority == "Emergency").sum()),
        "breaches_avoided": int(a.breached.sum() - b.breached.sum()),
    }


def by_group(a: pd.DataFrame, b: pd.DataFrame, col: str) -> pd.DataFrame:
    """Breach and misroute rates by a grouping column, as-is vs to-be."""
    g = pd.DataFrame({
        "requests": a.groupby(col).size(),
        "asis_breach_rate": a.groupby(col).breached.mean(),
        "tobe_breach_rate": b.groupby(col).breached.mean(),
        "asis_misroute_rate": a.groupby(col).misrouted.mean(),
        "tobe_misroute_rate": b.groupby(col).misrouted.mean(),
        "asis_median_hours": a.groupby(col).first_response_hours.median(),
        "tobe_median_hours": b.groupby(col).first_response_hours.median(),
    })
    return g.round(4).reset_index()


def sensitivity(df: pd.DataFrame, a: pd.DataFrame) -> pd.DataFrame:
    """How the to-be breach rate moves if customers pick the wrong trade more or less often (A-02)."""
    rows = []
    for rate in (0.03, 0.06, 0.12, 0.20):
        b = tobe(df, wrong_type_rate=rate)
        rows.append({"wrong_type_rate": rate, "tobe_breach_rate": round(b.breached.mean(), 4),
                     "asis_breach_rate": round(a.breached.mean(), 4)})
    return pd.DataFrame(rows)


def charts(ch: pd.DataFrame, pr: pd.DataFrame) -> None:
    """Save the two README charts."""
    ASSETS.mkdir(parents=True, exist_ok=True)
    for frame, col, name, title in (
        (ch, "channel", "breach_by_channel.png", "SLA breach rate by channel"),
        (pr, "true_priority", "breach_by_priority.png", "SLA breach rate by priority"),
    ):
        x = np.arange(len(frame))
        fig, ax = plt.subplots(figsize=(6.5, 3.6))
        ax.bar(x - 0.2, frame.asis_breach_rate * 100, 0.4, label="As-is (manual triage)", color="#9aa5b1")
        ax.bar(x + 0.2, frame.tobe_breach_rate * 100, 0.4, label="To-be (rules-based intake)", color="#1f3864")
        ax.set_xticks(x, frame[col])
        ax.set_ylabel("% of requests breaching SLA")
        ax.set_title(title)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False)
        fig.tight_layout()
        fig.savefig(ASSETS / name, dpi=150)
        plt.close(fig)


def main() -> dict:
    df = generate()
    a, b = asis(df), tobe(df)
    metrics = summarize(a, b)
    ch, pr = by_group(a, b, "channel"), by_group(a, b, "true_priority")
    sens = sensitivity(df, a)
    charts(ch, pr)

    OUT.mkdir(exist_ok=True)
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
    with pd.ExcelWriter(OUT / "intake_analysis.xlsx") as xl:
        pd.DataFrame(list(metrics.items()), columns=["metric", "value"]).to_excel(xl, "Summary", index=False)
        ch.to_excel(xl, "By Channel", index=False)
        pr.to_excel(xl, "By Priority", index=False)
        sens.to_excel(xl, "Sensitivity", index=False)
        df.to_excel(xl, "Request Data", index=False)
    print(json.dumps(metrics, indent=2))
    print(ch.to_string(index=False))
    print(pr.to_string(index=False))
    print(sens.to_string(index=False))
    return metrics


if __name__ == "__main__":
    main()
