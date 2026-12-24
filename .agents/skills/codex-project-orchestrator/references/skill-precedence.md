# Skill Composition and Precedence

Use the smallest useful set of engineering skills. The orchestrator routes work; it does not replace specialist instructions.

## Decision order

1. **User request and repository instructions:** applicable `AGENTS.md`, explicit constraints, acceptance criteria and existing user changes.
2. **Platform constraints:** the confirmed language, framework, CMS, runtime, database and deployment environment.
3. **Task specialist:** the skill responsible for the requested work, such as backend/API, database, debugging, WordPress or documentation.
4. **Cross-cutting quality:** security, testing, code review and release workflow when the task warrants them.
5. **Architecture:** software-architecture for consequential boundaries, migrations or technical trade-offs, not every small code change.

This is a precedence model, not a mandatory loading sequence. Do not activate all skills by default.

## Tie-breakers

| Concern | Primary authority | Supporting skills | Rule |
|---|---|---|---|
| Project conventions and existing architecture | Repository instructions and inspected code | All relevant skills | Do not replace a working convention without evidence and a reason. |
| Platform APIs and lifecycle | Platform-specific skill | Modern web, backend or database as relevant | Platform guidance governs platform contracts; general guidance must fit them. |
| WordPress themes, plugins, hooks and WooCommerce | `wordpress-development` | Security, database, testing | Activate only for confirmed WordPress work. |
| API contracts and service boundaries | `backend-api-engineering` | Software architecture, security, testing | Architecture skill supports significant decisions; API skill owns implementation detail. |
| Schema, migrations and query performance | `database-engineering` | Backend/API, testing | Preserve integrity, compatibility and rollback requirements. |
| Root-cause investigation | `debugging` | Relevant platform skill, testing | Reproduce and isolate before prescribing broad refactors. |
| Security controls and threat mitigation | `security-engineering` | Platform skill, code review | Security requirements are not overridden by convenience or style preferences. |
| Test strategy and evidence | `testing-quality-engineering` | Task specialist | Test the changed behaviour and report exact evidence. |
| Review of an existing diff | `code-review` | Security, platform skill | Report actionable findings; do not silently rewrite code during review. |
| Release, commit and PR preparation | `git-release-workflow` | Testing, documentation | Never publish, push or deploy without explicit authorization. |

## Conflict resolution

- Follow explicit user requirements unless they conflict with safety, security or repository constraints that must be preserved.
- Inspect the actual code and runtime targets before choosing between generic and platform-specific advice.
- Prefer the narrower specialist for implementation details and the platform skill for platform contracts.
- Security and data-integrity requirements cannot be weakened to satisfy style or speed preferences.
- Do not add dependencies or architecture layers solely because a skill describes them as options.
- If project evidence is insufficient and the decision is consequential, state the trade-off and ask one focused question.
- Report unverified assumptions and checks honestly.

## WordPress scope

`wordpress-development` is an opt-in platform adapter. Use it for WordPress themes, plugins, hooks, REST routes, WooCommerce, CMS data structures and WordPress-specific debugging. Do not activate it for general PHP, static websites or unrelated backend work merely because WordPress is one skill in this collection.
