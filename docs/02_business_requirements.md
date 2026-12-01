# 02 · Business Requirements Document

**Project:** Service Request Intake Redesign (Ridgeway Home Services, fictional)
**Version:** 1.0 · **Status:** Ready for sign-off

## 1. Objectives and success metrics

| ID | Objective | Metric | As-is (model) | Target |
|---|---|---|---|---|
| OBJ-01 | Respond within target time | % of requests breaching SLA | 13.6% | ≤ 7% |
| OBJ-02 | Reach the right team first time | Misroute rate | 12.0% | ≤ 6% |
| OBJ-03 | Treat emergencies as emergencies | Emergency SLA breach rate | 52.1% | ≤ 15% |

As-is figures come from the baseline in `src/analysis.py`; the modeled to-be results are in the README.

## 2. Scope
**In:** one structured intake form used by customers (web) and agents (phone, email), automatic priority and routing rules, an exceptions queue, and a weekly SLA report.
**Out:** technician scheduling, invoicing, the customer mobile app.

## 3. Business rules

| ID | Rule |
|---|---|
| BR-01 | Route each complete request to the regional team for its trade (e.g. HVAC + North → `HVAC-North`). |
| BR-02 | If the description mentions a hazard keyword (gas smell, sparking, smoke, flooding, burst pipe, no heat, carbon monoxide, exposed wire), set priority to Emergency regardless of the customer's choice. Customers may raise priority but never lower it below what the keywords indicate. |
| BR-03 | Response-time targets from submission to first technician contact: Emergency 2h, Urgent 8h, Routine 48h. |
| BR-04 | A request is complete only if it has customer ID, service type, region, description and phone. Incomplete requests return to the submitter and are never routed. |

## 4. Functional requirements

| ID | Requirement | Rule | Priority |
|---|---|---|---|
| FR-01 | The intake form captures customer ID, service type (pick list), region (from address), description and phone. | BR-04 | Must |
| FR-02 | The form blocks submission and names each missing required field. | BR-04 | Must |
| FR-03 | The system assigns priority using the hazard keyword rule. | BR-02 | Must |
| FR-04 | The system routes complete requests to the correct regional team automatically. | BR-01 | Must |
| FR-05 | The system stamps each request with its SLA due time. | BR-03 | Must |
| FR-06 | Team leads can send a misrouted request to another team in one step, with a reason code. | BR-01 | Should |
| FR-07 | Agents use the same form for phone and email requests. | BR-04 | Must |
| FR-08 | Operations gets a weekly report of SLA breach and misroute rates by channel, priority and team. | BR-03 | Should |

## 5. Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | The form works on mobile browsers. |
| NFR-02 | Routing happens within 6 minutes of submission (assumption A-01). |
| NFR-03 | Customer phone numbers are visible only to dispatch and the assigned team. |

## 6. Assumptions, dependencies and risks
See `07_raid_log.md`.

## 7. Approvals (simulated)
Operations Director (sponsor), Dispatch Lead (process owner), IT Manager.
