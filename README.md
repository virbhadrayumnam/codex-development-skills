# Codex Development Skills

A practical, extensible collection of original Agent Skills for software engineering with OpenAI Codex.

**Published by Mitrang Technologies**

## Part of Mitrang Open Source

This repository is part of **Mitrang Open Source**, a collection of practical, independently maintained resources from [Mitrang Technologies](https://mitrang.com/).

Explore the companion project: [Antigravity Design Skills](https://github.com/virbhadrayumnam/antigravity-design-skills).

The projects share contribution and quality principles, but maintain separate scopes, release versions and compatibility claims.


## Version 0.1.1

The initial foundation release includes one project orchestrator and ten focused engineering skills, plus contribution guidance, evaluation scenarios and automated manifest validation.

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
| [Software Architecture](.agents/skills/software-architecture/SKILL.md) | Evaluates system boundaries, data flow, modules and technical trade-offs. |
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

## Skill precedence and composition

The project orchestrator selects the smallest useful set of skills. Use the [skill precedence guide](.agents/skills/codex-project-orchestrator/references/skill-precedence.md) when multiple specialists apply.

Project instructions and existing architecture remain authoritative. Platform-specific skills own their platform conventions; task specialists own the requested outcome; security and testing guidance apply where relevant. WordPress Development is an opt-in platform skill, not a default for general software work.

## Installation

Clone this repository or copy the skill directories into your project. For repeatable team use, pin a Git tag or commit and use the selected-skill installer.

Repository-level installation:

```text
your-project/
└── .agents/
    └── skills/
        ├── codex-project-orchestrator/
        ├── software-architecture/
        ├── modern-web-development/
        ├── wordpress-development/
        ├── backend-api-engineering/
        ├── database-engineering/
        ├── debugging/
        ├── testing-quality-engineering/
        ├── code-review/
        ├── git-release-workflow/
        ├── security-engineering/
        └── documentation-engineering/
```

Personal installation uses `~/.agents/skills/`. Copy only the skill folders you need. Keep project-specific instructions in applicable `AGENTS.md` files.

### Repeatable installation and updates

Check out this repository at an exact release tag or commit, then install selected skills:

```bash
git clone https://github.com/virbhadrayumnam/codex-development-skills.git
cd codex-development-skills
git checkout <release-tag-or-commit>
python scripts/install_skills.py --source . --dest ../your-project --project-root \
  --skills codex-project-orchestrator wordpress-development code-review
```

List available skills with `python scripts/install_skills.py --source . --dest . --list`. The installer copies selected folders and references, refuses to overwrite existing skill folders, and reports the checked-out source revision. Pin the checkout yourself and record the tag or commit in your project documentation.

Invoke a skill explicitly in Codex using its name, for example:

```text
$codex-project-orchestrator
$wordpress-development
$code-review
```

Codex may also select available skills based on their descriptions. Check the current Codex documentation for client-specific discovery and invocation details.

## Working with AGENTS.md

Skills do not replace project instructions. Codex should read applicable `AGENTS.md` files before working. Use those files for repository-specific commands, conventions, architecture constraints and development policies. Use skills for reusable workflows and specialist guidance.

## Validation

Run the manifest validator locally:

```bash
python scripts/validate_skills.py
```

GitHub Actions runs the same validator when relevant skill or validation files change.

Evaluation prompts live in [tests/skill-evaluations.md](tests/skill-evaluations.md). They are test scenarios, not claims of completed evaluations.

## Design principles

- Inspect the real repository before suggesting changes.
- Respect project instructions and user changes.
- Prefer small, complete, maintainable implementations.
- Avoid unnecessary frameworks and dependencies.
- Preserve existing behaviour unless change is requested.
- Treat security, accessibility and performance as engineering concerns.
- Test the behaviour that changed.
- Report evidence honestly and identify unverified areas.

## Compatibility

This project follows the Agent Skills folder convention and is designed for OpenAI Codex. Other compatible tools may also support the format, but invocation and discovery details can vary.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. See [LICENSE](LICENSE).

---

**Codex Development Skills**  
Mitrang Technologies · https://mitrang.com
