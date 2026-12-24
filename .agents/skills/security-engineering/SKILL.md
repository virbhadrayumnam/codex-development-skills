---
name: security-engineering
description: Applies threat-aware secure coding and security review to application changes. Use for authentication, authorization, file handling, user input, secrets, integrations, sensitive data or security audits.
---

# Security Engineering

Reduce realistic security risk without inventing guarantees. Follow current platform and framework security guidance.

## Threat model
- Identify assets, actors, trust boundaries and entry points.
- Consider attacker capabilities and likely abuse cases.
- Prioritize risks by impact, exploitability and exposure.
- Read repository instructions and inspect existing security controls.

## Identity and authorization
- Separate authentication from authorization.
- Enforce least privilege on every protected action and resource.
- Check object-level ownership to prevent IDOR-style access.
- Use established session and token mechanisms.
- Protect account recovery, privilege changes and administrative actions.

## Input and output
- Validate input against explicit schemas and business rules.
- Use parameterized queries and context-aware output encoding.
- Avoid unsafe HTML, shell, SQL, template and deserialization operations.
- Limit file size, type, path and storage permissions.
- Treat uploaded files and third-party responses as untrusted.

## Secrets and sensitive data
- Keep secrets in supported secret stores or environment configuration.
- Never commit credentials, tokens, private keys or production data.
- Minimize sensitive data collection and retention.
- Redact secrets and personal information from logs and errors.
- Apply appropriate encryption in transit and at rest based on system requirements.

## Web and service risks
Consider CSRF, XSS, SQL/command injection, SSRF, path traversal, request smuggling, open redirects, insecure CORS, rate-limit bypass, race conditions and dependency compromise when relevant.

## Dependencies and operations
- Review dependency origin, maintenance and permissions.
- Keep dependencies patched through the project's normal process.
- Use secure defaults and restrict network, filesystem and process privileges.
- Add audit logging for security-relevant actions without logging secrets.

## Verification
- Test denied access as well as successful access.
- Test malformed, oversized and hostile inputs safely.
- Use static analysis and dependency scanning when available.
- Do not run destructive exploit tests against production systems without authorization.
- Report scope, evidence and limitations; do not claim complete security.

## Output
Summarize threats addressed, controls applied, tests run and residual risks.
