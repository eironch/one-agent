---
description: Automated Live Debugging & Correction Loop (Build-Error-Fix-Audit)
---

This workflow implements a recursive "Build-Error-Fix" loop using the `live-debug-controller.js`.

### 1. Initialization
Start the controller in a separate terminal:
// turbo
`node .agent/scripts/live-debug-controller.js`

### 2. State Machine

#### **CODING** (You are here)
After implementing changes, signal the controller to run the system:
- Update `status.md` with the string: `GO_RUN` (include a timestamp).

#### **STARTING**
The controller detects `GO_RUN` and:
- Attempts to start the Server and Client.
- Monitors logs for errors.

#### **FIXING**
If the controller detects a crash or error:
- It writes the error logs to `.agent/logs/live_debug_error.log`.
- It updates `.agent/status.md` to `FIXING`.
- **Action**: You must read the logs, fix the code, and output `GO_RUN` to `.agent/status.md` again.

#### **STABLE**
If the system runs without errors for 10 seconds:
- The controller updates `status.md` to `STABLE`.
- **Action**: Verify the UI or functionality manually. If satisfied, output `GO_AUDIT` to `status.md`.

#### **AUDITING**
The controller detects `GO_AUDIT` and:
- Runs the Gemini CLI Auditor (`gemini -p ...`).
- Saves results to `.agent/audit_report.md`.
- Updates `status.md` to `AUDITED`.
- **Action**: Review the audit report. If fixes are needed, apply them and send `GO_RUN`.

#### **COMPLETE**
When the system is stable and the audit is clean:
- Output `GO_COMPLETE` to `status.md`.
- The controller will shut down the sub-processes and exit.

### Signal Dictionary
- `GO_RUN`: Begin/Restart validation loop.
- `GO_AUDIT`: Trigger deep architectural analysis.
- `GO_COMPLETE`: Finalize and exit.

### Error Monitoring
Always check `.agent/logs/live_debug_error.log` when in the **FIXING** state.
