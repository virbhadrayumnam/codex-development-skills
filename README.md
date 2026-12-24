# Codex Development Skills

A practical, extensible collection of original Agent Skills for software engineering with OpenAI Codex.

**Published by Mitrang Technologies**

## Purpose

Codex Development Skills helps Codex work effectively in real software repositories. It emphasizes repository understanding, safe implementation, engineering quality, verification and clear delivery.

The collection is designed to be stack-aware rather than framework-prescriptive. Skills inspect the current project and follow its established conventions.

## Skills

### Orchestration
| Skill | Purpose |
|---|---|
| [Codex Project Orchestrator](.agents/skills/codex-project-orchestrator/SKILL.md) | Coordinates repository exploration, planning, implementation, testing, review and delivery. |

### Core engineering skills
| Skill | Purpose |
|---|---|
| [Software Architecture](.agents/skills/software-architecture/SKILL.md) | Evaluates system boundaries, modules, data flow and architectural decisions. |
| [Modern Web Development](.agents/skills/modern-web-development/SKILL.md) | Builds standards-based web interfaces with modern HTML, CSS and JavaScript. |
| [WordPress Development](.agents/skills/wordpress-development/SKILL.md) | Develops maintainable WordPress themes, plugins, integrations and WooCommerce features. |
| [Backend & API Engineering](.agents/skills/backend-api-engineering/SKILL.md) | Designs and implements server-side services and reliable API contracts. |
| [Database Engineering](.agents/skills/database-engineering/SKILL.md) | Handles schema design, migrations, data integrity, indexing and query performance. |
| [Debugging](.agents/skills/debugging/SKILL.md) | Reproduces failures, isolates root causes and verifies fixes. |
| [Testing & Quality Engineering](.agents/skills/testing-quality-engineering/SKILL.md) | Creates focused test strategies and automated checks. |
| [Code Review](.agents/skills/code-review/SKILL.md) | Reviews changes for defects, regressions, security and maintainability. |
| [Git & Release Workflow](.agents/skills/git-release-workflow/SKILL.md) | Manages clean diffs, branches, commits, pull requests and release preparation. |
| [Security Engineering](.agents/skills/security-engineering/SKILL.md) | Applies secure coding practices and threat-aware review. |
| [Documentation Engineering](.agents/skills/documentation-engineering/SKILL.md) | Produces useful developer, API and operational documentation. |

The initial release starts with the orchestrator. Specialist skills will be added as they are authored and evaluated.

## Installation

Clone or copy this repository into your project, then make its skills available from the repository-level Agent Skills folder:

```text
your-project/
└── .agents/
    └── skills/
        └── codex-project-orchestrator/
            └── SKILL.md
```

Alternatively, copy individual skill directories into the Codex personal skills directory:

```text
~/.agents/skills/
```

Repository-level skills belong in `.agents/skills/`. Codex also supports personal skills in `~/.agents/skills/`. Check the current Codex documentation for supported discovery and invocation behaviour in your client.

Invoke an installed skill explicitly using its name, for example:

```text
$codex-project-orchestrator
```

Skills can also be selected by Codex when their descriptions match the task. Explicit invocation is useful when you need a particular workflow.

## Working with AGENTS.md

Skills do not replace project instructions. Codex should read applicable `AGENTS.md` files before working. Use those files for repository-specific commands, conventions, architecture constraints and development policies. Use skills for reusable workflows and specialist guidance.

## Design principles

- Inspect the real repository before suggesting changes.
- Respect project instructions and user changes.
- Prefer small, complete, maintainable implementations.
- Avoid unnecessary frameworks and dependencies.
- Preserve existing behaviour unless change is requested.
- Treat security, accessibility and performance as engineering concerns.
- Test the behaviour that changed.
- Report evidence honestly and identify unverified areas.

## Evaluation

Evaluation prompts and a scoring rubric will be maintained in `tests/skill-evaluations.md`. Do not treat example prompts as proof that a skill has been tested.

## Compatibility

This project follows the Agent Skills folder convention and is designed for OpenAI Codex. Other compatible tools may also support the format, but invocation and discovery details can vary.

## Contributing

Contributions should be original, actionable, scoped and tested. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. See [LICENSE](LICENSE).

---

**Codex Development Skills**  
Mitrang Technologies · https://mitrang.com
