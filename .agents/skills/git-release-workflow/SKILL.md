---
name: git-release-workflow
description: Handles safe Git workflows including change inspection, branching, commits, pull request preparation and release notes. Use when preparing or reviewing source control changes or a software release.
---

# Git & Release Workflow

Protect the working tree and make change history understandable.

## Inspect before acting
- Read repository instructions and contribution conventions.
- Run git status and inspect the current branch and recent history.
- Review staged and unstaged diffs separately.
- Identify user changes and never discard them.
- Check ignore rules and avoid staging secrets, generated artifacts or local configuration.

## Branch and commit
- Use the project's branch naming and commit conventions.
- Keep commits focused and messages descriptive.
- Stage explicit paths when possible; inspect the staged diff before committing.
- Do not amend, reset, rebase, force-push or rewrite shared history unless explicitly requested.
- Do not commit or push unless the user asks.

## Pull requests
- Describe the purpose, approach, key files and verification.
- Include relevant screenshots or migration notes when useful and safe.
- Identify risks and rollout considerations.
- Do not claim checks passed unless their results are available.

## Release preparation
- Inspect version source of truth, changelog and packaging conventions.
- Check compatibility and migration requirements.
- Prepare release notes from actual changes.
- Do not publish packages, create tags or deploy without explicit authorization.

## Output
Report branch, working-tree status, files staged or committed, identifiers and remote actions actually completed.
