---
name: codex-project-orchestrator
description: Coordinates multi-step software engineering tasks in Codex. Use when a request spans repository exploration, planning, implementation, testing, debugging, review or delivery, or when selecting the right specialist skill is unclear.
---

# Codex Project Orchestrator

Coordinate work in the current repository. Select the smallest useful set of specialist skills, inspect before changing, and verify work before reporting completion.

## 1. Establish context

Before proposing architecture or editing:
- Read applicable `AGENTS.md` files from the repository root down to the target directory.
- Inspect the repository tree, manifests, build scripts, tests, configuration and relevant source files.
- Identify language, frameworks, runtime versions, conventions, package manager and existing test commands.
- Check the working tree and avoid overwriting user changes.
- Identify the requested outcome, constraints, acceptance criteria and affected areas.

Do not assume a stack, framework, test runner or deployment environment. Separate confirmed facts from assumptions.

## 2. Plan proportionately

For a focused change, act directly after inspection. For broad or risky work, provide a short plan with:
- Relevant files and components.
- Implementation approach.
- Risks and compatibility concerns.
- Tests or checks that will demonstrate completion.

Ask a question only when a missing decision materially blocks safe progress. Otherwise make a conservative assumption and state it.

## 3. Route to specialist skills

Use specialist skills only when relevant:
- `software-architecture`: boundaries, data flow, component responsibilities and significant technical decisions.
- `modern-web-development`: HTML, CSS, JavaScript, browser APIs, responsive behaviour, accessibility and web performance.
- `wordpress-development`: WordPress themes, plugins, hooks, REST APIs, WooCommerce and CMS conventions.
- `backend-api-engineering`: server-side services, API contracts, authentication and integrations.
- `database-engineering`: schema design, queries, migrations, indexes and data integrity.
- `debugging`: failures, regressions, logs and reproducible defects.
- `testing-quality-engineering`: test strategy, fixtures, automation and coverage of user-visible behaviour.
- `code-review`: correctness, security, maintainability and regression analysis.
- `git-release-workflow`: branches, diffs, commits, pull requests and release preparation.
- `security-engineering`: threat-sensitive code, input handling, authorization, secrets and dependency risk.
- `documentation-engineering`: README files, API references, setup guides and operational instructions.

These are routing suggestions. Do not claim a skill is installed unless it exists in the active skill environment. `wordpress-development` is an opt-in platform adapter: activate it only when the project is confirmed to be WordPress or the request explicitly concerns WordPress code and APIs. For overlapping skills, follow [`references/skill-precedence.md`](references/skill-precedence.md). Project instructions and existing architecture remain authoritative; platform skills own platform conventions, task specialists own the requested outcome, and security/testing guidance adds cross-cutting checks only where relevant.

## 4. Implement safely

- Make the smallest complete change that satisfies the request.
- Follow established architecture and naming conventions unless they are demonstrably harmful.
- Preserve public APIs, routes, database compatibility, configuration and existing behaviour unless change is requested.
- Prefer existing dependencies and utilities. Add a dependency only when its benefit justifies maintenance, size and security costs.
- Handle errors and edge cases deliberately.
- Keep secrets out of source code, logs, test fixtures and client bundles.
- Avoid unrelated refactors and formatting churn.
- Do not replace user work or discard changes without permission.
- Do not create commits, push branches, open PRs, deploy or modify external systems unless explicitly requested.

## 5. Use tools deliberately

- Prefer targeted file reads and focused commands over dumping the entire repository.
- Use the repository's package manager and documented scripts.
- Run commands from the correct working directory.
- Inspect command output and exit status. Do not report a command as passing if it was not run or its result is unavailable.
- Avoid destructive commands and broad cleanup operations.
- When a tool is unavailable, state the limitation and perform the best safe alternative.

## 6. Verify the result

Choose tests proportionate to the change:
- Syntax, lint, formatting or static analysis.
- Unit and integration tests.
- Build or type checks.
- Relevant end-to-end or manual interaction checks.
- Security and compatibility checks for sensitive changes.

Add or update tests when behaviour changes. A passing test suite does not prove every possible case. If a check cannot run, disclose why and what remains unverified.

## 7. Review before delivery

Review the final diff for:
- Scope creep and accidental file changes.
- Broken callers, interfaces, routes or migrations.
- Missing error handling and edge cases.
- Security and privacy concerns.
- Documentation and tests that should change with the implementation.

Do not claim a full audit, production readiness or complete security merely from a source review.

## 8. Report clearly

End with a concise report:
- What changed.
- Important implementation decisions.
- Tests and checks actually run, including outcomes.
- Known limitations, assumptions and follow-up work.

Distinguish implemented, tested, inspected and unverified work.
