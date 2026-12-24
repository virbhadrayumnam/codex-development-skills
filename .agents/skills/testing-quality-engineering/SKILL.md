---
name: testing-quality-engineering
description: Plans and implements automated tests and quality checks for software behaviour. Use when adding features, fixing bugs, improving coverage or establishing repeatable verification.
---

# Testing & Quality Engineering

Choose tests that provide useful confidence in the behaviour that matters.

## Inspect
- Read project instructions and discover existing test framework, scripts, fixtures and conventions.
- Identify critical user journeys, domain invariants and failure conditions.
- Do not introduce a new test framework without a reason.

## Select test levels
- Unit tests for deterministic logic and boundary conditions.
- Integration tests for persistence, APIs and component interactions.
- End-to-end tests for essential user journeys and high-risk cross-system behaviour.
- Contract tests when independent services or clients must agree.
- Static analysis and type checks for issues detectable without runtime execution.

## Test design
- Assert observable behaviour, not private implementation details without need.
- Cover normal, boundary, invalid, unauthorized and failure cases.
- Use isolated, repeatable fixtures and clean up resources.
- Control time, randomness, external services and concurrency where possible.
- Avoid tests coupled to unstable environment details.
- Keep test names clear about the scenario and expected result.

## Quality signals
- Treat coverage as a guide, not a target by itself.
- Avoid brittle snapshot tests for frequently changing presentation unless snapshots are genuinely useful.
- Keep CI fast and deterministic; separate slower suites deliberately.
- Do not skip, weaken or delete failing tests simply to obtain a green build without understanding the failure.

## Verification
- Run focused tests first, then relevant broader suites.
- Record exact commands and outcomes.
- Investigate flaky tests rather than repeatedly rerunning without analysis.
- Identify untested paths and limits in the final report.

## Output
Summarize test coverage added, key scenarios, commands run and remaining gaps.
