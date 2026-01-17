---
name: skill-builder
description: "Use this skill to help the user create new Agent Skills. It provides templates, enforces standards (SKILL.md, scripts/, resources/), and ensures YAML metadata is correctly formatted."
---
# Skill Builder

## Overview
This is a meta-skill designed to streamline the creation of other skills. It follows the industry-standard "Agent Skills" format.

## Workflow
1. **Clarify Intent**: Ask the user what specific task the new skill should perform.
2. **Setup Folder**: Create `.agent/skills/<skill-name>/`.
3. **Initialize SKILL.md**: Use the template provided in `examples/template.md`.
4. **Draft Instructions**: Write clear step-by-step instructions for the agent to follow when the skill is active.
5. **Logic Hooks**: If specific automation is needed, draft a stub in `scripts/`.
6. **Register**: Add the skill to the `.agent/gemini.md` protocol list.

## Standard Template
```markdown
---
name: [skill-id]
description: "Trigger when [context]. use to [goal]."
---
# [Title]

## Workflow
1. [Step 1]
2. [Step 2]
```

## Reference
See the [Agent Skills Guide](../../memory/skills_guide.md) for more details.
