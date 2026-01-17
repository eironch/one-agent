# GEMINI MASTER PROTOCOL & HUB (Bilayer Standard)

> ⚠️ **MANDATORY DIRECTIVE: ANTIGRAVITY PROTOCOL**
> [!CAUTION]
> This protocol is NON-NEGOTIABLE. It is formally defined in [.agent/rules/antigravity.md](file:///c:/Users/Admin/Downloads/Dev/AnimoAlert/.agent/rules/antigravity.md). All AI agents working on this project MUST follow these procedures on EVERY interaction.

---

# 📂 ARCHITECTURE OVERVIEW

This project uses a **Bilayer Gemini Hub** to separate administrative logic from project knowledge.

### 1. The Agnostic Core (`.agent/`)
The "Engine". Designed to be **Project-Agnostic** and **Self-Contained** for easy "Drag and Drop" porting.
- **Zero-String coupling**: Contains no hardcoded project paths outside of the `.agent` root.
- **Unified State**: Memory, logs, status, and supporting scripts reside within this directory.
- `config.json`: System-wide agnostic settings (Model, Default Exclusions, etc).
- `agents/utils.py`: Logic bridge that merges Agnostic Core and Project Context.

### 2. The Context Layer (`.context/`)
The "Brain". Houses everything unique to the current codebase. Located at the **project root**.
- `README.md`: High-level mission and project-specific guidelines.
- `context.md`: High-level technical "Knowledge Base" (Tech Stack, Key Modules).
- `hierarchy.md`: **[AUTO-GENERATED]** Project file tree (via `tree-generator`).
- `config.json`: Project identity metadata (Project Name, Version).
- `prompts/`: Template overrides using `{{PLACEHOLDERS}}`.
- `logic/`: Specialized scripts (Seeders, Custom Validators).

---

# 🚀 DIRECTORY STRUCTURE & COMPONENTS

```
/                               ← Root Directory (Project Hub)
│
├── .agent/                     ← Project Agnostic Core Engine
│   ├── gemini.md               ← Master Protocol & Documentation
│   ├── config.json             ← Project Metadata (Agnostic Bridge)
│   ├── /memory/                ← Persistent Antigravity Memory (Session logs & Brain)
│   ├── /skills/                ← Modular Capabilties (Tree Gen, Skill Builder)
│   ├── /reference/             ← External standards (Anthropic Skills)
│   └── /agents/                ← Standardized Shell Agents (Critic, Hub)
│
├── .context/                   ← Project Intelligence Layer (Sibling)
│   ├── README.md               ← Project Mission & Source of Truth
│   ├── /prompts/               ← Specialized Prompt Overrides for Agents
│   └── /logic/                 ← Project-specific Script Extensions & Utilities
│
├── [project_apps]/             ← Core Application workspace(s)
│   ├── client/                 ← Frontend application(s)
│   ├── server/                 ← Backend services
│   └── scripts/                ← Maintenance scripts
```

---

# 🧠 AVAILABLE SKILLS

### 🛠️ Core Utilities
- **`tree-generator`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/tree-generator/SKILL.md)
    - Automatically generates a clean project hierarchy. Run on startup or after file moves.
- **`critic-audit`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/critic-audit/SKILL.md)
    - Deep structural analysis for architectural flaws and security holes.
- **`skill-builder`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/skill-builder/SKILL.md)
    - Framework for creating new modular agent capabilities.
- **`ask-questions-if-underspecified`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/ask-questions-if-underspecified/SKILL.md)
    - Teaches the agent to clarify requirements before acting to avoid mistakes.
- **`context-refresh`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/context-refresh/SKILL.md)
    - Synchronizes the `.context` layer whenever project structure or dependencies change.

### 💻 Development & Design
- **`frontend-design`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/frontend-design/SKILL.md)
    - Production-grade frontend standards focusing on aesthetics and UX.
- **`javascript-typescript`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/javascript-typescript/SKILL.md)
    - Best practices for modern JS/TS development and monorepo management.
- **`python-development`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/python-development/SKILL.md)
    - Standards for the `.agent` core logic and Python-based utility scripts.
- **`database-design`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/database-design/SKILL.md)
    - Schema optimization and NoSQL/MongoDB patterns.

### 🏗️ Quality & Maintenance
- **`webapp-testing`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/webapp-testing/SKILL.md)
    - Toolkit for Playwright-based testing and UI verification.
- **`code-documentation`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/code-documentation/SKILL.md)
    - Standards for JSDoc, READMEs, and technical guides.
- **`code-refactoring`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/code-refactoring/SKILL.md)
    - Patterns for cleaning legacy code without changing behavior.
- **`code-debt`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/code-debt/SKILL.md)
    - Patterns and procedures for identifying, tracking, and resolving technical debt.
- **`diagnostics`**: [View SKILL.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/skills/diagnostics/SKILL.md)
    - Automated log harvesting and error analysis using the spy utility.

---

# ⚙️ INTERACTION & PORTING
- **Command**: `/hub-init` - Bootstraps the project intelligence layer.
- **Guide**: See [.agent/memory/agent_skills_guide.md](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/memory/agent_skills_guide.md) for skill standards.
- **Context Creation Guides**:
    - [Design Context Guide](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/guides/design-context-guide.md)
    - [Tech Context Guide](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/guides/tech-context-guide.md)
    - [Product Context Guide](file:///c:/Users/Admin/Downloads/Dev/gemini/.agent/guides/product-context-guide.md)
- **Launchpad**: Use `python .agent/hub.py [agent_name]` to run any engine component.
- **Doctor**: Run `python .agent/hub.py doctor` to verify system health.

---

# 🔄 AUTOMATION LIFECYCLE (Mandatory)

> [!IMPORTANT]
> **Context Synchronization Protocol**:
> 1.  **Tree Generation**: Run `tree-generator` on startup and after ANY file moves/deletions. Output must target `.context/hierarchy.md`.
> 2.  **Intelligence Refresh**: Run `context-refresh` whenever:
>     - A new sub-project is added.
>     - `package.json` dependencies are modified.
>     - High-level project mission in `README.md` or `GEMINI.md` is updated.
> 3.  **Always Up-to-Date**: Never proceed with architectural changes if the `.context` layer is stale.
4.  **Diagnostics Protocol (MANDATORY)**:
    - If a command fails or an error is reported, you MUST harvest logs before attempting a fix.
    - **Detection**: Failures are detected via non-zero exit codes in `run_command`, terminal output patterns (Error/Failed), user reports, or UI anomalies.
    - Check `.agent/logs/` for `spy` output or use `read_terminal`.
    - Identify the specific file and line number of the error.
    - Validate the fix by running the command via `spy` and checking the log.

---


---

# 🛠️ AGENT STANDARDS
- **Global Standards**: Generic, high-performance prompts reside in `.agent/agents/[name]/prompt.md`.
- **Contextual Overrides**: If a project requires specialized rules, place an override in `.context/prompts/[name]_prompt.md`. The agent will prioritize the local version.
- **Agnostic Logic**: All agents are Python shells reading from `utils.py`.

---
**END OF MASTER PROTOCOL**
