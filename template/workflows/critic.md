---
description: Perform a high-level system audit for architectural flaws and logic holes.
---

To perform a system-wide audit and identify "HOLES" in the architecture:

1.  **Run Audit Script**: Execute the specialized audit tool.
    // turbo
    `python .agent/skills/critic-audit/scripts/run-audit.py`

2.  **Review Report**: Locate and read the generated `critic_report.md` in the project root or `.agent/memory/`.
3.  **Cross-Reference**: Cross-reference the "HOLES" found in the report with the current implementation.
4.  **Prioritize Remediations**: Follow the checklist provided in the report to fix:
    - Casing mismatches between systems.
    - Security vulnerabilities.
    - Requirement gaps relative to the SRS.
5.  **Re-Audit**: Run the workflow again after fixes to confirm the holes are closed.
