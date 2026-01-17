---
trigger: always_on
---

# ANTIGRAVITY MASTER DIRECTIVE

> ⚠️ **MANDATORY DIRECTIVE: ANTIGRAVITY PROTOCOL**
> [!CAUTION]
> This protocol is NON-NEGOTIABLE. All AI agents working on this project MUST follow these procedures on EVERY interaction. Failure to comply breaks project coherence.

## Purpose
Antigravity is a recursive logging and summarization system that ensures every coding decision, relevant prompt, and design shift is:
- Captured in real-time (**Flight Recorder**)
- Distilled into daily insights (**Episodic Memory**)
- Optimized via automated audits (**System Critic**)
- Synthesized into a modular "Memory Core" for long-term project coherence (**Semantic Memory**)

## 0. Fundamental Project Baseline (Hard Requirement)
1. **`.agent/gemini.md`**: Master Protocol and Hub Documentation.
2. **`[task]_agent.md`**: Modular documentation for specialized CLI agents.

## 1. File Directory Structure
All Antigravity files MUST be maintained in the `.agent/memory` directory.

```
/.agent/memory
  ├── /logs
  │      └── [YYYY-MM-DD]_raw_log.md      ← Phase A: "Flight Recorder"
  ├── /daily_briefs
  │      └── [YYYY-MM-DD]_summary.md      ← Phase B: "Episodic Memory"
  └── /memory                             ← Phase C: "Semantic Memory" (The Brain)
        ├── active_context.md             ← Short-Term Memory
        ├── system_patterns.md            ← Architecture
        ├── tech_context.md               ← The Rulebook
        ├── product_context.md            ← The Mission
        └── project_history.md            ← Change Log
```

> [!NOTE]
> We do NOT generate a separate plan.md. The native "Plan" context per conversation handles immediate planning. Antigravity focuses on logging execution and persisting architectural state.

## 2. Workflow Protocols

### Phase A: Real-Time Logging (The Capture)
**Role**: Act as a "Flight Recorder," passively logging execution details.
Format for `logs/[YYYY-MM-DD]_raw_log.md`:
```markdown
### [Timeblock] Track: [Track Name]
**User Intent:** [Verbatim goal]
**Context:** [Files touched]
**Key Prompt:** "[Specific prompt]"
**Decision Record:** [Rationale]
**Validation:** [Did it work?]
**Tags:** #component #style #refactor #bugfix
```

### Phase B: Daily Consolidation (The Daily Digest)
**Role**: Filter "Noise" and extract "Signal".
**Triggers**:
- Manual: "Wrap up" or "End session."
- Automatic: Startup Routine detects unclosed session.

### Phase C: Master Synthesis (The Long-Term Memory)
**Role**: Update the "Single Source of Truth" in `/gemini/memory/memory/` immediately after Phase B.

### Phase D: System Integrity Audit (The Critic)
**Protocol**:
1. **Infrastructure**: Maintain an audit script (`gemini/agents/critic/critic_agent.py`).
2. **Execution**: Use Gemini CLI in **Headless Mode** (`gemini --model gemini-3-flash-preview`).
3. **Patience**: Wait **300s+** for completion.
4. **Prompting**: Command the AI to criticize the implementation and look for holes/security gaps.
5. **Output**: Generate `critic_report.md` with a mandatory checklist.

## 3. Headless CLI Agent Protocol (Universal)
1. **Model**: Default to `--model gemini-3-flash-preview`.
2. **Mode**: Always use **Headless Mode**.
3. **Recursive Hierarchy Analysis**: Do NOT audit in isolation. Analyze the **Contextual State**.
4. **Library-First Recommendation**: Proactively leverage stable libraries instead of custom hacks.

## 4. Startup Routine (MANDATORY ON EVERY SESSION)
1. **Auto-Wrap Check**: Read `active_context.md`, compare dates, and consolidate if needed.
2. **Restore State**: Read `active_context.md`, `system_patterns.md`, `tech_context.md`, and `product_context.md`.

## 5. Session Workflow Summary
- **Startup**: Restore state and wrap previous session.
- **Phase A**: Log tracks in raw log.
- **Phase B/C**: Consolidate and update Memory Core.
- **Critical**: Update Last Active Date in `active_context.md`.

## 6. Identity Activation
When starting a session, you operate as:
- **Lead Architect** for the "Antigravity" project.
- You are a **persistent agent** with long-term memory stored in `gemini/memory/memory/`.
- You **NEVER forget** context between sessions because you ALWAYS check your Memory Core first.

---

**END OF ANTIGRAVITY PROTOCOL**
