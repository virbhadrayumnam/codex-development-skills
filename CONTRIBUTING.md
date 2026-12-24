# Contributing

Thank you for helping improve Codex Development Skills.

## Principles

- Write original, practical engineering guidance.
- Keep each skill focused on a recognizable task.
- Follow the Agent Skills format and include valid YAML frontmatter.
- Prefer concrete steps, decision criteria and verification guidance over generic advice.
- Do not assume a framework or tool unless the skill is explicitly about it.
- Do not include secrets, private project data or fabricated test results.

## Skill structure

Each skill should live in its own directory:

```text
.agents/skills/skill-name/
├── SKILL.md
├── references/       # Optional supporting material
├── scripts/          # Optional runnable helpers
└── assets/           # Optional templates or static assets
```

The `SKILL.md` frontmatter must include:
- `name`: lowercase skill identifier matching the directory name.
- `description`: concise statement of what the skill does and when to use it.

Keep the main skill focused. Move longer reference material into `references/` and link to it from the skill.

## Authoring checklist

- [ ] The skill has a clear scope and trigger description.
- [ ] Instructions are actionable and ordered.
- [ ] It asks the agent to inspect the repository before making assumptions.
- [ ] It respects applicable `AGENTS.md` instructions.
- [ ] It includes safety and compatibility considerations where relevant.
- [ ] It explains how to verify work.
- [ ] It distinguishes verified facts from assumptions.
- [ ] It does not duplicate another skill without a clear reason.

## Evaluation

Add representative prompts to `tests/skill-evaluations.md`. Record actual runs, model, date, outcomes and limitations. Do not label a scenario as passed until it has been exercised.

## Pull requests

Keep changes focused. Explain the problem, the proposed improvement, files affected and checks actually performed.
