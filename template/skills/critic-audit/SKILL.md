---
name: critic-audit
description: "Trigger this skill to perform a high-level system audit. It searches for architectural flaws, security holes, design system mismatches, and logical inconsistencies across the entire codebase."
---
# Critic Audit Skill

## Overview
This skill leverages a specialized Critic Agent to perform deep structural analysis of the codebase. Unlike standard unit testing or UI verification, the Critic Audit looks for "HOLES" in logic, security, and architecture.

## Workflow
1.  **Context Gathering**: The skill automatically harvests the relevant project context (SRS, Design Docs, and key Source Files).
2.  **Audit Execution**: It runs the Critic Agent logic, which cross-references implementation against requirements.
3.  **Hole Detection**: It specifically looks for:
    *   Casing mismatches between frontend and backend.
    *   Invalid API routes or mismatched endpoints.
    *   Security vulnerabilities (JWT, NoSQL injection).
    *   Requirement gaps (Features missing from SRS).
4.  **Report Generation**: Outputs a standard `critic_report.md` with a mandatory task checklist for remediation.

## Commands
```bash
python scripts/run-audit.py
```

## Recommended Use
- Pre-merge architectural review.
- Security hardening phases.
- Verifying complex feature integrations across the full stack.
