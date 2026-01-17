---
name: live-debug
description: Trigger this skill to enter a recursive build-fix-audit loop. It automates process management and crash detection.
---

# Live Debug Skill

This skill allows the agent to maintain a high-frequency development loop by offloading process monitoring and log harvesting to a local controller script.

## When to use
- Implementing new features that require server-client coordination.
- Fixing complex runtime bugs.
- Performing architectural audits on live-running systems.

## Prerequisites
- Node.js installed.
- `gemini` CLI tool for auditing.
- `pnpm` for project dependencies.

## Design Philosophy
The `.agent` directory is designed to be **project-agnostic** and **drag-and-drop** ready. All state (memory, logs, status) and supporting scripts are contained within this folder to ensure easy migration between different project environments.

## Usage
1. **Activate Controller**: Start the background process manager.
   ```bash
   node .agent/scripts/live-debug-controller.js
   ```
2. **Implementation**: Write your code changes.
3. **Signal Run**: When ready to test, write to `.agent/status.md`:
   ```markdown
   GO_RUN [Timestamp]
   ```
4. **Diagnosis**: If the controller transitions to `FIXING`, read `.agent/logs/live_debug_error.log`.
5. **Audit**: Once stable, trigger the auditor:
   ```markdown
   GO_AUDIT [Timestamp]
   ```
6. **Finalize**: Once verified, signal completion:
   ```markdown
   GO_COMPLETE [Timestamp]
   ```

## Best Practices
- **Watch the logs**: The controller is fast but basic. For complex hangs, you may still need `read_terminal`.
- **Atomic Commits**: Even though the loop is fast, try to keep changes atomic so the audit is targeted.
- **Cleanup**: Always ensure `GO_COMPLETE` is sent to shut down background processes.
