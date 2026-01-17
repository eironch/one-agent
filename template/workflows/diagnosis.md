---
description: How to diagnose and fix errors using captured logs
---

If the user reports an error or if you suspect a build failure:

1.  **Check for Spy Logs**: Look in `.agent/logs/` for any recently updated `.log` files.
2.  **Scan for Errors**: Use `grep_search` or `read_terminal` to find "Error", "Failed", "Exception", or "Duplicate" patterns in the logs or active terminals.
3.  **Analyze Context**: Once an error is found, read the surrounding lines to understand the cause (e.g., missing exports, syntax errors, port conflicts).
4.  **Propose Fixes**: Apply the standard Antigravity protocol to fix the identified issue.
5.  **Verify**: Ask the user to restart the process via the `spy` utility or check the logs again to confirm the fix.

// turbo
## Quick Diagnostic
To quickly see the last 50 lines of a log:
`tail -n 50 .agent/logs/[name].log`
