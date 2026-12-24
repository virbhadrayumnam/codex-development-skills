---
name: backend-api-engineering
description: Designs and implements reliable backend services, HTTP APIs, authentication, integrations and asynchronous workflows. Use when adding or changing server-side capabilities or API contracts.
---

# Backend & API Engineering

Deliver predictable server-side behaviour with explicit contracts, safe data handling and operational visibility.

## Inspect
- Read project instructions, service entry points, runtime configuration and tests.
- Identify framework conventions, deployment constraints and existing API clients.
- Trace authentication, authorization, persistence and integration paths before editing.

## Contract design
- Define resources, methods, request and response schemas, status codes and error formats.
- Validate input at the boundary and return actionable, non-sensitive errors.
- Keep authentication separate from authorization.
- Apply least-privilege checks to every protected resource.
- Use pagination, filtering and sorting consistently where collections require them.
- Version breaking contracts deliberately.

## Reliability
- Set timeouts for network calls.
- Use bounded retries only for transient failures and only when operations are safe to retry.
- Make non-idempotent operations idempotent where practical.
- Handle partial failure, rate limits and upstream errors explicitly.
- Use transactions for related state changes.
- Avoid unbounded concurrency and unbounded queues.
- Add structured logs and useful metrics without leaking personal or secret data.

## Security
- Validate content type, size, format and values.
- Apply authorization at the resource/action level.
- Protect secrets in environment or secret-management systems.
- Consider SSRF, injection, deserialization, path traversal, CSRF and abuse limits as relevant.
- Use secure transport and appropriate cookie/token practices.
- Never trust client-side validation.

## Maintainability
- Follow existing layering and dependency injection conventions.
- Keep domain rules independent of transport where appropriate.
- Document important compatibility and deprecation decisions.
- Avoid introducing a new framework without a concrete requirement.

## Verification
- Test success, validation failure, unauthorized access, not-found, conflict and upstream failure cases as relevant.
- Test pagination and idempotency where implemented.
- Run integration tests against controlled fixtures, not live production systems unless explicitly authorized.
- Disclose unavailable external dependencies and untested paths.

## Output
Summarize contract changes, authorization model, data-flow changes, tests and operational considerations.
