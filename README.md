# Service Request Intake Redesign: An AI-Assisted Business Analysis Case

A complete business analysis package for a fictional home-services company whose manual triage process makes customers wait and sends jobs to the wrong team. It runs from discovery to a requirements doc, user stories, BPMN-style process flows, UAT test cases and a data-backed business case. Every AI-drafted piece is checked against its source by automated tests.

> All companies, people and data are fictional. The 6,000-request dataset is synthetic and generated from a seeded script.

## Results

Modeled on 6,000 requests over 12 months (`output/metrics.json`):

| Metric | As-is (manual triage) | To-be (rules-based intake) | BRD target |
|---|---|---|---|
| Requests missing response-time target | 13.6% | 5.8% | ≤ 7% ✅ |
| Emergencies missing the 2-hour target | 52.1% | 11.6% | ≤ 15% ✅ |
| Requests sent to the wrong team | 12.0% | 5.9% | ≤ 6% ✅ |
| Median time to first response | 8.75 h | 5.84 h | n/a |

That is **468 fewer missed targets a year**. Email requests improve most (23.5% → 5.7% missed), because they no longer wait in a shared inbox.

![SLA breach by channel](docs/assets/breach_by_channel.png)
![SLA breach by priority](docs/assets/breach_by_priority.png)

**Sensitivity:** the biggest assumption is how often customers pick the wrong trade on the new form (A-02, base case 6%). At 3% the modeled miss rate is 5.1%; at 12%, 8.0%; at 20%, 10.5%. The to-be process still beats today's 13.6% in every case (each rate is a separate random draw; see the Sensitivity tab).

## Deliverables

| # | Document | What it shows |
|---|---|---|
| 1 | [Discovery notes](docs/01_discovery_notes.md) | Stakeholder interviews, pain points, problem statement |
| 2 | [Business requirements (BRD)](docs/02_business_requirements.md) | Objectives and metrics, scope, business rules, functional and non-functional requirements |
| 3 | [User stories](docs/03_user_stories.md) | 7 stories with Given/When/Then acceptance criteria; also exported for Jira (`output/jira_import.csv`) |
| 4 | [Process flows](docs/04_process_flows.md) | As-is and to-be swimlane diagrams (Mermaid, BPMN conventions) |
| 5 | [UAT test cases](docs/05_uat_test_cases.md) | 13 test cases (9 automated) and a defect log |
| 6 | [AI use and validation log](docs/06_ai_validation_log.md) | How each AI-assisted draft is checked; AI risk checklist (hallucination, bias, privacy, prompt injection) |
| 7 | [RAID log](docs/07_raid_log.md) | Risks, assumptions, issues, dependencies, decisions and lessons learned |
| – | `output/intake_analysis.xlsx` | Excel workbook: summary, by channel, by priority, sensitivity, raw data |
| – | `output/traceability_matrix.csv` | Requirement → story → test case matrix |

## How it works

```
src/generate_data.py   synthetic request log modeled on the discovery findings
src/business_rules.py  the to-be rules (BR-01..BR-04): validation, hazard priority, routing, SLA
src/analysis.py        as-is baseline vs to-be model, charts, Excel workbook, sensitivity test
src/traceability.py    parses the docs and checks every requirement, story and test case links up
src/export_jira.py     user stories → Jira CSV import file
tests/                 automated UAT cases + traceability and number checks (15 tests)
```

The tests do more than test code. They fail if a story cites a requirement that doesn't exist, if a Must requirement has no story or test case, or if a number in this README doesn't match a fresh run of the analysis.

## Run it

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analysis.py
python src/traceability.py
python src/export_jira.py
pytest
```

## Skills demonstrated

- **Business analysis:** stakeholder discovery, problem framing, requirements gathering, business rules, user stories and acceptance criteria, process mapping (as-is/to-be, BPMN conventions), UAT and defect tracking
- **Data analysis:** Python (pandas), Excel output, baseline metrics, opportunity sizing, sensitivity analysis
- **AI-native delivery:** AI-assisted drafting with source validation, and a responsible-AI checklist covering hallucinations, bias, data privacy and prompt injection
- **Delivery practice:** Agile backlog (Jira import), RAID log, decision log, traceability matrix, documented assumptions

## Limitations

The to-be results come from a model, not a pilot. They rest on assumptions A-01 to A-04 in the RAID log. The hazard keyword rule catches every under-stated emergency here only because the synthetic descriptions were built from the same keyword list (risk R-02). Real customers word things differently, which is why the plan includes a pilot (DEC-02) and a monthly review of missed emergencies.
