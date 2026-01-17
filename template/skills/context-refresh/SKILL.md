---
name: context-refresh
description: "Trigger this skill to synchronize the .context directory with the current state of the codebase. It should be run whenever project dependencies, sub-projects, or high-level goals change to maintain project intelligence accuracy."
---
# Context Refresh Skill

## Overview
This skill ensures the Project Intelligence Layer in `.context/` is a living entity, evolving alongside the codebase.

## Workflow
1. Detect structural or dependency changes across the monorepo.
2. Execute the refresh script: `node scripts/refresh-context.js`.
3. The script verifies:
    - Tech stack additions (e.g., new libraries in `package.json`).
    - New sub-projects or modules.
    - Architectural shifts documented in `README.md` or `GEMINI.md`.
4. Updates `.context/config.json`, `.context/context.md`, and `.context/README.md`.
5. Triggers `tree-generator` to update `.context/hierarchy.md`.

## Commands
```bash
node scripts/refresh-context.js
```

## Configuration
The script targets specific files like `package.json`, `pnpm-workspace.yaml`, and root-level documentation files to extract its data.
