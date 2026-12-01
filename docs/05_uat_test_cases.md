# 05 · UAT Test Cases

Test cases marked **Automated** are also run by `pytest` against `src/business_rules.py` (see `tests/test_business_rules.py`). The rest are manual UAT scripts for business users.

| ID | Story | Scenario | Steps | Expected result | Type |
|---|---|---|---|---|---|
| UAT-01 | US-01 | Missing phone | Submit form with phone blank | Blocked; "phone" listed as missing | Automated |
| UAT-02 | US-01 | Several missing fields | Submit with region and description blank | Both fields listed; request not routed | Automated |
| UAT-03 | US-01 | Complete request | Submit all required fields | Confirmation with request number | Manual |
| UAT-04 | US-02 | Hazard overrides customer choice | Description "smell gas in kitchen", priority Urgent | Priority = Emergency | Automated |
| UAT-05 | US-02 | No hazard keeps choice | Description "slow drain", priority Urgent | Priority = Urgent | Automated |
| UAT-06 | US-02 | Keyword case-insensitive | Description "SPARKING outlet", priority Routine | Priority = Emergency | Automated |
| UAT-07 | US-03 | Correct routing | Plumbing + West | Routed to `Plumbing-West` | Automated |
| UAT-08 | US-03 | Unknown trade rejected | Service type "Roofing" | Error, not routed | Automated |
| UAT-09 | US-04 | Emergency due time | Emergency at 09:00 | Due 11:00 (2h) | Automated |
| UAT-10 | US-04 | Routine due time | Routine Monday 09:00 | Due Wednesday 09:00 (48h) | Automated |
| UAT-11 | US-05 | Reassign misrouted job | Reassign HVAC-North → Electrical-North, reason "Wrong trade" | Request in new queue; reason logged | Manual |
| UAT-12 | US-06 | Agent form | Open agent view during a call | Same form plus Channel field | Manual |
| UAT-13 | US-07 | Weekly report | Run report for a test week | Breach and misroute rates by channel, priority, team | Manual |

## Defect log (from a simulated UAT round)

| ID | Found in | Description | Severity | Resolution |
|---|---|---|---|---|
| DEF-01 | UAT-06 | Keyword check was case-sensitive; "SPARKING" did not trigger Emergency | High | Lower-case the description before matching; covered by automated test |
| DEF-02 | UAT-04 | "smell gas" did not match the keyword "gas smell" | High | Added "smell gas" to the keyword list; covered by automated test |
