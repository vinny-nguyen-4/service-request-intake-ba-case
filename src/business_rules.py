"""Business rules for the to-be service request intake process.

Each rule carries the requirement ID it implements (see docs/02_business_requirements.md)
so the code, the requirements and the UAT test cases trace to each other.
"""
from __future__ import annotations

from dataclasses import dataclass

SERVICE_TYPES = ("HVAC", "Plumbing", "Electrical", "Appliance")
REGIONS = ("North", "South", "East", "West")
PRIORITIES = ("Emergency", "Urgent", "Routine")

# BR-03: response-time targets (hours from request to first technician contact)
SLA_HOURS = {"Emergency": 2, "Urgent": 8, "Routine": 48}

# BR-02: words in the description that force Emergency priority
EMERGENCY_KEYWORDS = (
    "gas smell", "smell gas", "sparking", "smoke", "flooding", "burst pipe",
    "no heat", "carbon monoxide", "exposed wire",
)

# BR-04: fields the intake form must capture before a request can be routed
REQUIRED_FIELDS = ("customer_id", "service_type", "region", "description", "phone")


@dataclass(frozen=True)
class IntakeResult:
    """Outcome of running a request through the to-be rules."""

    valid: bool
    missing_fields: tuple[str, ...]
    priority: str | None
    team: str | None
    sla_hours: int | None


def missing_fields(request: dict) -> tuple[str, ...]:
    """BR-04: return required fields that are absent or blank."""
    return tuple(f for f in REQUIRED_FIELDS if not str(request.get(f) or "").strip())


def assign_priority(description: str, customer_priority: str) -> str:
    """BR-02: emergency keywords override the customer's choice; otherwise keep it.

    A customer may never lower a request below what the keywords indicate, but may
    raise a routine-sounding request to Urgent or Emergency themselves.
    """
    text = description.lower()
    if any(k in text for k in EMERGENCY_KEYWORDS):
        return "Emergency"
    if customer_priority not in PRIORITIES:
        return "Routine"
    return customer_priority


def route_team(service_type: str, region: str) -> str:
    """BR-01: route to the regional team for the trade, e.g. 'HVAC-North'."""
    if service_type not in SERVICE_TYPES:
        raise ValueError(f"Unknown service type: {service_type}")
    if region not in REGIONS:
        raise ValueError(f"Unknown region: {region}")
    return f"{service_type}-{region}"


def process_request(request: dict) -> IntakeResult:
    """Apply BR-01 to BR-04 to one request submitted through the new intake form."""
    gaps = missing_fields(request)
    if gaps:
        # BR-04: incomplete requests go back to the customer/agent, never to a team
        return IntakeResult(False, gaps, None, None, None)
    priority = assign_priority(request["description"], request.get("priority", "Routine"))
    return IntakeResult(
        True, (), priority, route_team(request["service_type"], request["region"]), SLA_HOURS[priority]
    )
