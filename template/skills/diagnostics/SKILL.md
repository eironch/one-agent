---
name: diagnostics
description: Automated log harvesting and error analysis using the spy utility.
---

# Diagnostics Skill

This skill provides the logic for automatically identifying and fixing errors by analyzing terminal logs and captured output.

## Detection Phase

The agent should trigger this skill whenever:
- A command fails (exit code != 0).
- The user reports an error (e.g., "build failed", "syntax error").
- A process crashes or hangs.
- Explicit invocation via `/diagnosis` workflow.

## Execution Steps

1.  **Harvest Logs**:
    - Locate relevant logs in `.agent/logs/`.
    - If no `spy` logs exist, attempt to read active terminals using `read_terminal`.
2.  **Scan for "Signal"**:
    - Search for keywords: `Error:`, `Failed:`, `SyntaxError`, `Duplicate`, `ReferenceError`.
    - Use `grep_search` to find the exact line numbers in the source code.
3.  **Trace Context**:
    - Read 10-20 lines around the error in the log to understand the trigger.
    - View the corresponding source code files.
4.  **Resolve & Verify**:
    - Apply fixes using `replace_file_content`.
    - Run the command again using `spy` to verify the fix in the log.

## Best Practices
- **Never guess**: Always read the log or terminal output before proposing a fix.
- **Use absolute paths**: When reading logs or files, ensure paths are correct.
- **Clean logs**: If logs are too large, focus on the last 100 lines using `tail` logic via `read_terminal` or script.
