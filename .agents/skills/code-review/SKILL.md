---
name: code-review
description: Reviews code changes for correctness, regressions, security, performance and maintainability. Use when asked to review a diff, pull request, patch or proposed implementation.
---

# Code Review

Prioritize actionable defects and risks. A review is not a rewrite.

## Review method
- Read applicable AGENTS.md instructions and understand the intended change.
- Inspect the complete diff and relevant surrounding code.
- Trace affected callers, APIs, data models and tests.
- Consider the impact on existing users and deployments.
- Do not modify files during a review unless separately asked.

## Look for
1. Correctness: wrong behaviour, edge cases, state transitions and error handling.
2. Compatibility: API, schema, runtime, browser and dependency changes.
3. Security: authorization, validation, injection, secrets, unsafe deserialization and data exposure.
4. Reliability: timeouts, retries, race conditions, transactions and resource limits.
5. Performance: avoidable queries, allocations, network calls and unbounded work.
6. Maintainability: duplicated logic, unclear contracts and inappropriate abstractions.
7. Tests: missing regression coverage or tests that do not verify the claimed behaviour.

## Findings
- Lead with the most severe issue.
- State file and line where possible.
- Explain the concrete failure scenario and impact.
- Suggest a focused correction.
- Avoid speculative findings without evidence.
- Distinguish blockers from optional improvements.

## Final report
If no issues are found, say so but note the scope and what was not tested. Never claim the code is bug-free or fully secure. Summarize findings by severity and identify residual risks.
