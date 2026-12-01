# 07 · RAID Log (Risks, Assumptions, Issues, Dependencies) and Decisions

## Assumptions
| ID | Assumption | Used in | How to confirm |
|---|---|---|---|
| A-01 | Rules route a complete request within ~6 minutes | To-be model, NFR-02 | Timing test in the pilot |
| A-02 | Customers pick the wrong trade on the new form ~6% of the time | To-be misroute rate | Pilot data; sensitivity tested at 3–20% |
| A-03 | A misroute still costs ~7.5 hours on average | To-be model | Measure after one-step reassign goes live |
| A-04 | Team call-back time once a request arrives does not change | Both models | Weekly report (FR-08) |

## Risks
| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R-01 | If customers pick the wrong trade 20% of the time, breach rate improves less (10.5% vs 13.6% today) | Medium | Plain-language trade descriptions with photos on the form; track misroutes weekly |
| R-02 | The keyword rule catches 100% of under-stated emergencies in this model only because test descriptions use the keyword list. Real customers word things differently | High | Review missed emergencies monthly and extend the list; agents can always raise priority |
| R-03 | Agents skip the form for "quick" phone calls | Medium | Make the form the only way to create a job in the scheduling tool |

## Issues
| ID | Issue | Owner | Status |
|---|---|---|---|
| I-01 | Two UAT defects in keyword matching (DEF-01, DEF-02) | BA / Dev | Closed |

## Dependencies
| ID | Dependency |
|---|---|
| D-01 | Scheduling tool must accept imports with team and SLA due time fields |
| D-02 | Address-to-region lookup for the form |

## Decisions
| ID | Decision | Why |
|---|---|---|
| DEC-01 | Use deterministic keyword rules, not an AI model, to set priority | Predictable, testable and auditable for safety-critical jobs; AI can suggest new keywords for human review |
| DEC-02 | Pilot in one region before full rollout | Confirms A-01 to A-03 with real data |

## Lessons learned
- Ask "what does the customer actually type?" early: both UAT defects came from word order and capitalization.
- Sensitivity testing an assumption (A-02) turned a single forecast into a range leadership can plan around.
