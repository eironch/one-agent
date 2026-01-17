---
name: tree-generator
description: "Run this skill to generate a clean, readable project file tree. Use it when the user asks for a directory structure, when files are created/deleted, or as part of a session startup routine. It automatically excludes node_modules and other irrelevant artifacts."
---
# Tree Generator Skill

## Overview
This skill automates the generation of a project file tree. It ensures that the documentation in `GEMINI.md` or other protocol files remains accurate even as the project grows.

## Workflow
1. Identify the project root directory.
2. Execute the generator script: `node scripts/generate-tree.js`.
3. Capture the stdout and use it to update relevant documentation files.
4. If a specific "Documentation Update" is requested, wrap the tree in a code block.

## Commands
```bash
node scripts/generate-tree.js
```

## Configuration
The script in `scripts/generate-tree.js` contains a list of `EXCLUDES` that can be modified to hide specific folders.
