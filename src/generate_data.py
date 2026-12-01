"""Generate a synthetic 12-month log of service requests for a fictional company.

All data is made up (seeded, reproducible). The as-is process is modeled on the pain
points in docs/01_discovery_notes.md: manual triage by dispatchers, a slow shared email
inbox, and requests sent to the wrong team.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from business_rules import EMERGENCY_KEYWORDS, PRIORITIES, REGIONS, SERVICE_TYPES

SEED = 42
N_REQUESTS = 6000
OUT = Path(__file__).resolve().parents[1] / "data" / "service_requests.csv"

ROUTINE_TEXT = [
    "annual tune-up", "dripping faucet", "outlet not working", "dryer is noisy",
    "thermostat replacement", "slow drain", "light fixture install", "fridge not cooling well",
]


def generate(n: int = N_REQUESTS, seed: int = SEED) -> pd.DataFrame:
    """Return one row per request with as-is timings and the facts the to-be model needs."""
    rng = np.random.default_rng(seed)
    channel = rng.choice(["Phone", "Email", "Web"], n, p=[0.50, 0.30, 0.20])
    service = rng.choice(SERVICE_TYPES, n, p=[0.35, 0.30, 0.20, 0.15])
    region = rng.choice(REGIONS, n)
    priority = rng.choice(PRIORITIES, n, p=[0.08, 0.27, 0.65])
    created = pd.Timestamp("2025-12-01") + pd.to_timedelta(rng.integers(0, 365 * 24 * 60, n), unit="m")

    # Descriptions: true emergencies mention a hazard; some customers under-state priority
    desc = []
    for p in priority:
        if p == "Emergency":
            desc.append(rng.choice(EMERGENCY_KEYWORDS))
        else:
            desc.append(rng.choice(ROUTINE_TEXT))
    desc = np.array(desc, dtype=object)
    understated = (priority == "Emergency") & (rng.random(n) < 0.30)
    customer_priority = np.where(understated, "Urgent", priority)

    # As-is triage wait (hours) depends on channel: email sits in a shared inbox
    triage_mean = {"Phone": 0.25, "Email": 5.0, "Web": 2.0}
    triage = np.array([rng.exponential(triage_mean[c]) for c in channel])
    # Dispatchers prioritise by what the customer said, so under-stated emergencies wait in queue
    triage = np.where(understated, triage + rng.exponential(2.0, n), triage)

    # As-is misrouting: dispatcher guesses the trade from a free-text note
    misroute_p = {"Phone": 0.08, "Email": 0.20, "Web": 0.12}
    misrouted = rng.random(n) < np.array([misroute_p[c] for c in channel])
    reroute_delay = np.where(misrouted, rng.uniform(3, 12, n), 0.0)

    # Time for the right team to call back once it has the request (same in both models)
    team_wait_mean = {"Emergency": 0.6, "Urgent": 3.0, "Routine": 14.0}
    team_wait = np.array([rng.exponential(team_wait_mean[p]) for p in priority])

    # Customer picks the wrong trade on the new form ~6% of the time (assumption A-02)
    wrong_type_on_form = rng.random(n) < 0.06

    df = pd.DataFrame({
        "request_id": [f"SR-{i:05d}" for i in range(1, n + 1)],
        "created_at": created,
        "channel": channel,
        "service_type": service,
        "region": region,
        "true_priority": priority,
        "customer_priority": customer_priority,
        "description": desc,
        "asis_triage_hours": triage.round(2),
        "asis_misrouted": misrouted,
        "asis_reroute_hours": reroute_delay.round(2),
        "team_wait_hours": team_wait.round(2),
        "tobe_wrong_type_selected": wrong_type_on_form,
    })
    return df.sort_values("created_at").reset_index(drop=True)


if __name__ == "__main__":
    OUT.parent.mkdir(exist_ok=True)
    data = generate()
    data.to_csv(OUT, index=False)
    print(f"Wrote {len(data):,} requests to {OUT}")
