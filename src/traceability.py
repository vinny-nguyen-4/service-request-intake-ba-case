"""Requirements traceability checks across the BA documents.

Builds a matrix: requirement (FR) -> user stories (US) -> UAT test cases, and reports
gaps. Run directly to print the matrix and write output/traceability_matrix.csv.
"""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

DOCS = Path(__file__).resolve().parents[1] / "docs"


def requirements() -> dict[str, str]:
    """FR id -> MoSCoW priority, parsed from the BRD functional requirements table."""
    text = (DOCS / "02_business_requirements.md").read_text()
    return {m[0]: m[1] for m in re.findall(r"^\| (FR-\d+) \|.*\| (Must|Should|Could) \|$", text, re.M)}


def stories() -> dict[str, list[str]]:
    """US id -> FR ids it covers, parsed from the user stories doc."""
    text = (DOCS / "03_user_stories.md").read_text()
    out: dict[str, list[str]] = {}
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        sid = re.match(r"(US-\d+)", block).group(1)
        covers = re.search(r"\*\*Covers:\*\* (.+)", block).group(1)
        out[sid] = re.findall(r"FR-\d+", covers)
    return out


def tests() -> dict[str, str]:
    """UAT id -> story id, parsed from the UAT table."""
    text = (DOCS / "05_uat_test_cases.md").read_text()
    return dict(re.findall(r"^\| (UAT-\d+) \| (US-\d+) \|", text, re.M))


def matrix() -> pd.DataFrame:
    """One row per requirement with its stories and test cases."""
    st, ts = stories(), tests()
    rows = []
    for fr, prio in requirements().items():
        us = [s for s, frs in st.items() if fr in frs]
        uat = [t for t, s in ts.items() if s in us]
        rows.append({"requirement": fr, "priority": prio, "stories": ", ".join(us), "uat_cases": ", ".join(uat)})
    return pd.DataFrame(rows)


def gaps() -> list[str]:
    """Human-readable list of traceability gaps (empty list means fully traced)."""
    reqs, st, ts = requirements(), stories(), tests()
    problems = []
    for fr, prio in reqs.items():
        if prio == "Must" and not any(fr in frs for frs in st.values()):
            problems.append(f"{fr} (Must) has no user story")
    for sid, frs in st.items():
        problems += [f"{sid} cites unknown requirement {fr}" for fr in frs if fr not in reqs]
        if sid not in ts.values():
            problems.append(f"{sid} has no UAT test case")
    problems += [f"{t} points to unknown story {s}" for t, s in ts.items() if s not in st]
    return problems


if __name__ == "__main__":
    m = matrix()
    out = DOCS.parent / "output"
    out.mkdir(exist_ok=True)
    m.to_csv(out / "traceability_matrix.csv", index=False)
    print(m.to_string(index=False))
    print("Gaps:", gaps() or "none")
