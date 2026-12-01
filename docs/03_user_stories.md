# 03 · User Stories and Acceptance Criteria

Stories are written for a Jira backlog (`jira_import.csv` holds the same stories in import format). Each story lists the requirements it covers.

### US-01 · Submit a complete request
**As a** customer, **I want** a form that asks for everything a technician needs, **so that** I don't get called back for missing details.
**Covers:** FR-01, FR-02
- **Given** I leave the phone field blank, **when** I submit, **then** the form stops me and says "Phone is required".
- **Given** all required fields are filled, **when** I submit, **then** I see a confirmation with my request number.

### US-02 · Flag hazards automatically
**As a** customer care agent, **I want** hazards in the description to set Emergency priority, **so that** dangerous jobs are never left in the normal queue.
**Covers:** FR-03
- **Given** a description containing "gas smell" and a chosen priority of Urgent, **when** submitted, **then** priority is Emergency.
- **Given** a description with no hazard keyword and a chosen priority of Urgent, **when** submitted, **then** priority stays Urgent.

### US-03 · Route to the right team
**As a** dispatch lead, **I want** complete requests routed by trade and region, **so that** dispatchers stop assigning jobs by hand.
**Covers:** FR-04
- **Given** service type Plumbing and region West, **when** submitted, **then** the request goes to `Plumbing-West` within 6 minutes.

### US-04 · See the response deadline
**As a** regional team lead, **I want** each request to show its SLA due time, **so that** my team works the most urgent jobs first.
**Covers:** FR-05
- **Given** an Emergency submitted at 09:00, **then** the due time shows 11:00.
- **Given** a Routine submitted Monday 09:00, **then** the due time shows Wednesday 09:00.

### US-05 · Pass on a misrouted job
**As a** regional team lead, **I want** to reassign a wrong-trade request in one step, **so that** it reaches the right team without phone calls.
**Covers:** FR-06
- **Given** a request routed to `HVAC-North` that is electrical, **when** I reassign it with reason "Wrong trade", **then** it appears in `Electrical-North` and the reason is logged.

### US-06 · One form for every channel
**As a** customer care agent, **I want** to enter phone and email requests in the same form, **so that** every request follows the same rules.
**Covers:** FR-07, FR-01
- **Given** I am on a call, **when** I open the agent view, **then** I see the customer form with an extra "Channel" field.

### US-07 · Weekly SLA report
**As the** operations director, **I want** a weekly report of SLA breaches and misroutes, **so that** I can see where requests get stuck.
**Covers:** FR-08
- **Given** a week of requests, **when** the report runs Monday 07:00, **then** it shows breach and misroute rates by channel, priority and team.
