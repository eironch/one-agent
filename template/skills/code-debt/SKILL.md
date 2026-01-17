---
name: code-debt
description: Patterns and procedures for identifying, tracking, and resolving technical debt.
---

# Code Debt Cleanup Skill

## Overview
Technical debt (or code debt) is the accumulated cost of choosing an easy (or hacky) solution now instead of a better approach that would take longer. Over time, this makes the codebase harder to maintain, slower to develop in, and prone to bugs.

## One-Shot Examples

### 1. Duplicated Logic (DRY Violation)
**Before:**
```javascript
// Function A
function processUser() {
  const name = user.firstName + ' ' + user.lastName;
  const id = 'USER_' + Date.now();
  // ...
}

// Function B
function archiveUser() {
  const name = user.firstName + ' ' + user.lastName;
  const id = 'USER_' + Date.now();
  // ...
}
```
**After:**
```javascript
function formatUserMetadata(user) {
  return {
    name: `${user.firstName} ${user.lastName}`,
    id: `USER_${Date.now()}`
  };
}
```

### 2. Hardcoded Configuration
**Before:**
```javascript
const API_URL = "http://localhost:5000/api/v1";
```
**After:**
```javascript
const API_URL = process.env.API_URL || "http://localhost:5000/api/v1";
```

### 3. Stale Comments & TODOs
**Before:**
```javascript
// TODO: find a better way to check permissions
if (user.role === 'admin') { ... }
```
**After:**
```javascript
if (userHasPermission(user, 'MANAGE_RESOURCES')) { ... }
```

## Triggers
- **High Cognitive Load**: If you find yourself asking "what does this do?" for more than 30 seconds.
- **Fragile Logic**: Fixing a bug in one place breaks something unrelated.
- **Linting Fatigue**: Suppressing lint rules (e.g., `eslint-disable`) repeatedly.
- **"Smells"**: Large files (>300 lines), deep nesting (>3 levels), or functions with many arguments (>4).
- **Stale Artefacts**: Comments that no longer reflect the code or unused imports.

## Procedure
1.  **Audit**: Scan the file/component for the triggers above.
2.  **Decompose**: Break large functions into smaller, single-responsibility units.
3.  **Standardize**: Align with the project's design system and architectural patterns.
4.  **Verify**: Ensure NO functional changes (use unit tests or browser verification).
5.  **Log**: Update `active_context.md` or the `walkthrough.md` with the debt that was retired.
