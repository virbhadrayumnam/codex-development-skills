---
name: documentation-engineering
description: Writes and maintains developer documentation, READMEs, API references, setup guides and operational runbooks based on the actual implementation. Use when documenting code or improving project onboarding and maintenance.
---

# Documentation Engineering

Documentation should help a real reader complete a task accurately. Derive technical facts from the implementation and verified project behaviour.

## Inspect
- Read repository instructions, existing documentation and relevant source.
- Identify audience, task and assumed knowledge.
- Verify commands, environment variables, endpoints, file paths and configuration from the repository.
- Mark unknown or environment-specific details rather than inventing them.

## Structure
- README: purpose, prerequisites, installation, configuration, use, tests and support.
- Contributor guide: development setup, conventions, checks and contribution workflow.
- API reference: authentication, request/response schemas, errors, pagination and examples.
- Runbook: symptoms, diagnosis, safe recovery, escalation and rollback.
- Architecture decision record: context, decision, alternatives and consequences.

## Writing
- Put the most common task first.
- Use exact commands and show expected outcomes when verified.
- Explain placeholders and never include real secrets.
- Keep examples minimal, valid and consistent with the current API.
- Prefer relative links within the repository.
- Add diagrams only when they clarify a non-trivial system.
- Avoid duplicating information that already has a reliable source of truth.

## Maintenance
- Update docs when interfaces, configuration, setup or behaviour changes.
- Remove stale instructions and broken links.
- Keep version requirements aligned with manifests and CI.
- Test code snippets and commands where feasible.

## Verification
- Check paths, links and referenced scripts.
- Run documented commands in a clean environment when possible.
- Confirm API and configuration details against source.
- Distinguish tested instructions from examples that were not executed.

## Output
List documentation files changed, intended readers, checks performed and remaining assumptions.
