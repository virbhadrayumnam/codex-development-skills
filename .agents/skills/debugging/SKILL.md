---
name: debugging
description: Reproduces defects, isolates root causes and verifies fixes in software projects. Use when code behaves unexpectedly, tests fail, production issues are reported or error messages need investigation.
---

# Debugging

Find the cause before changing code. Avoid speculative patches that merely hide symptoms.

## 1. Establish a reproducible case
- Capture the exact error, expected behaviour, actual behaviour and affected environment.
- Read applicable AGENTS.md and inspect repository state.
- Identify the smallest reliable reproduction.
- Preserve relevant logs and input details while removing secrets and personal data.

## 2. Form hypotheses
- Trace the failing execution path and recent relevant changes.
- List plausible causes and what evidence would distinguish them.
- Inspect boundaries: inputs, state, persistence, network, concurrency and environment.
- Prefer evidence from stack traces, logs, tests and runtime inspection over assumptions.

## 3. Isolate
- Reduce the reproduction or add a focused failing test.
- Change one variable at a time where practical.
- Compare working and failing configurations.
- Check timing, retries, caching, permissions and version differences when relevant.

## 4. Fix
- Correct the underlying cause rather than suppressing the symptom.
- Keep the change scoped and consistent with architecture.
- Add regression coverage for the original failure.
- Avoid swallowing exceptions or weakening validation to make a test pass.

## 5. Verify
- Run the failing reproduction and relevant regression tests.
- Run nearby tests that could detect side effects.
- Inspect logs and state after the fix.
- Report any environment conditions that could not be reproduced.

## Output
Provide the root cause, evidence, fix, regression test and remaining uncertainty. Clearly separate a confirmed cause from a probable explanation.
