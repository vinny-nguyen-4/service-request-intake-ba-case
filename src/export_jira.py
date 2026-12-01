"""Export the user stories to a CSV that Jira's CSV importer accepts."""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def export(path: Path = ROOT / "output" / "jira_import.csv") -> int:
    """Write one Jira Story per user story; returns the number of rows written."""
    text = (ROOT / "docs" / "03_user_stories.md").read_text()
    rows = []
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        head, *body = block.strip().splitlines()
        sid, title = [p.strip() for p in head.split("·", 1)]
        story = next(line for line in body if line.startswith("**As"))
        criteria = [line[2:] for line in body if line.startswith("- ")]
        covers = re.search(r"\*\*Covers:\*\* (.+)", block).group(1)
        description = re.sub(r"\*\*", "", story) + "\n\nAcceptance criteria:\n" + "\n".join(
            "- " + re.sub(r"\*\*", "", c) for c in criteria)
        rows.append({"Issue Type": "Story", "Summary": f"{sid}: {title}", "Description": description,
                     "Labels": "intake-redesign " + covers.replace(", ", " ").replace("-", "")})
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    print(f"Wrote {export()} stories to output/jira_import.csv")
