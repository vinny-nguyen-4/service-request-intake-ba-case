# 01 · Discovery Notes

> **Case setup:** Ridgeway Home Services is a **fictional** residential HVAC, plumbing, electrical and appliance repair company with four regional teams. The interviews below are simulated to set up the case; no real company or person is described.

## Business goal
Leadership wants customers to hear from the right technician faster, especially in emergencies. Today 13.6% of service requests miss their response-time target (see `output/metrics.json`).

## Stakeholder interviews (summarized)

| Stakeholder | Role | Pain points raised | What success looks like |
|---|---|---|---|
| Operations Director | Sponsor | Missed response targets drive complaints and refunds; no reliable data on why | Fewer missed targets, a weekly view of where requests get stuck |
| Dispatch Lead | Process owner | Dispatchers retype every request and guess the trade from free text; the shared email inbox is checked "when we get to it" | No retyping; requests arrive already routed |
| Regional Team Lead (North) | End user | 1 in 8 jobs arrive at the wrong team and must be passed on, losing hours | Jobs arrive at the right team the first time |
| Customer Care Agent | End user | Callers describe gas smells or sparking but choose "Urgent", so the request waits in the normal queue | The system flags hazards no matter what priority the caller picks |
| IT Manager | Technology | Any new form must work on mobile and feed the existing scheduling tool | Use the current scheduling tool's import; no new platform |

## Workshop findings (as-is process)
1. Requests arrive by **phone (50%)**, **email (30%)** and a basic **web form (20%)** that only captures name and a free-text note.
2. A dispatcher reads each request, decides priority and trade, and assigns a regional team by hand.
3. Email requests wait the longest: the shared inbox has no owner during busy periods.
4. Misrouted jobs are passed between teams by phone, adding 3–12 hours.
5. Priority is whatever the customer said, so under-stated emergencies sit in the queue.

## Problem statement
Manual triage and free-text intake delay first response and send about 12% of requests to the wrong team. Emergencies are hit hardest: **52% miss the 2-hour target**.

## Out of scope
Technician scheduling, invoicing, and the customer mobile app.
