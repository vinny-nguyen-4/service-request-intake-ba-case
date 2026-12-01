"""Automated UAT cases (IDs match docs/05_uat_test_cases.md)."""
from datetime import datetime, timedelta

import pytest

from business_rules import SLA_HOURS, assign_priority, process_request, route_team

COMPLETE = {"customer_id": "C-100", "service_type": "Plumbing", "region": "West",
            "description": "slow drain", "phone": "555-0100", "priority": "Routine"}


def test_uat01_missing_phone_blocks_submission():
    r = process_request({**COMPLETE, "phone": ""})
    assert not r.valid and r.missing_fields == ("phone",) and r.team is None


def test_uat02_lists_every_missing_field():
    r = process_request({**COMPLETE, "region": " ", "description": None})
    assert set(r.missing_fields) == {"region", "description"} and r.team is None


def test_uat04_hazard_overrides_customer_choice():
    assert assign_priority("I smell gas in the kitchen", "Urgent") == "Emergency"


def test_uat05_no_hazard_keeps_customer_choice():
    assert assign_priority("slow drain", "Urgent") == "Urgent"


def test_uat06_keyword_match_ignores_case():
    assert assign_priority("SPARKING outlet", "Routine") == "Emergency"


def test_uat07_routes_by_trade_and_region():
    assert process_request(COMPLETE).team == "Plumbing-West"


def test_uat08_unknown_trade_is_rejected():
    with pytest.raises(ValueError):
        route_team("Roofing", "West")


@pytest.mark.parametrize("priority, start, due", [
    ("Emergency", datetime(2026, 1, 5, 9), datetime(2026, 1, 5, 11)),   # UAT-09
    ("Routine", datetime(2026, 1, 5, 9), datetime(2026, 1, 7, 9)),      # UAT-10 (Mon -> Wed)
])
def test_uat09_10_sla_due_time(priority, start, due):
    assert start + timedelta(hours=SLA_HOURS[priority]) == due


def test_invalid_customer_priority_defaults_to_routine():
    assert assign_priority("annual tune-up", "ASAP") == "Routine"
