"""Traceability and number checks: the documents must agree with each other and with the data."""
import json
import re
from pathlib import Path

from analysis import asis, summarize, tobe
from generate_data import generate
from traceability import gaps, matrix, requirements, stories

ROOT = Path(__file__).resolve().parents[1]


def test_no_traceability_gaps():
    assert gaps() == []


def test_every_must_requirement_has_a_test_case():
    m = matrix()
    assert (m[m.priority == "Must"].uat_cases != "").all()


def test_documents_parse():
    assert len(requirements()) == 8 and len(stories()) == 7


def test_metrics_reproducible():
    df = generate()
    fresh = summarize(asis(df), tobe(df))
    saved = json.loads((ROOT / "output" / "metrics.json").read_text())
    assert fresh == saved


def test_readme_numbers_match_metrics():
    m = json.loads((ROOT / "output" / "metrics.json").read_text())
    readme = (ROOT / "README.md").read_text()
    for key in ("asis_breach_rate", "tobe_breach_rate", "asis_emergency_breach_rate",
                "tobe_emergency_breach_rate", "asis_misroute_rate", "tobe_misroute_rate"):
        assert f"{m[key] * 100:.1f}%" in readme, key
    assert f"{m['breaches_avoided']:,}" in readme
    assert re.search(rf"{m['requests']:,}", readme)
