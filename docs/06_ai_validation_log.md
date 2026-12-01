# 06 · AI Use and Validation Log

AI tools (Claude) helped draft parts of this case. The rule for every deliverable: nothing AI-drafted is accepted unless it can be checked against a source (the discovery notes, the business rules, or the data). This log lists each check and how it is enforced, so a reviewer can repeat it.

| # | Deliverable | AI-assisted part | Check against source | How it is enforced |
|---|---|---|---|---|
| 1 | Discovery notes | Summary of interview themes | Every pain point in the summary must appear in the stakeholder table | Manual review |
| 2 | BRD and README metrics | Baseline and to-be figures | Every number must match `output/metrics.json` from a fresh run | `tests/test_traceability.py::test_readme_numbers_match_metrics` |
| 3 | Business rules | Hazard keyword list | Each UAT phrasing must trigger the expected priority | `tests/test_business_rules.py` |
| 4 | User stories | Acceptance criteria | Every story must cite at least one requirement that exists in the BRD | `tests/test_traceability.py` |
| 5 | UAT cases | Test scenarios | Every story has at least one UAT case, and every Must requirement has a story | `tests/test_traceability.py` |

## AI risk checklist
- **Hallucination:** figures are only accepted if they trace to the data (check 2); requirements only if they trace to the BRD (checks 4–5).
- **Bias:** routing uses only trade and region; no customer demographics are used for priority or routing.
- **Data privacy:** only synthetic data was shared with AI tools; customer phone numbers are restricted by NFR-03.
- **Prompt injection:** customer descriptions are treated as data. Priority is set by deterministic code (DEC-01), not an AI prompt, so text in a description cannot change how a request is handled.
