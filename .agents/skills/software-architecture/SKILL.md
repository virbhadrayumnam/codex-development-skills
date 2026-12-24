---
name: software-architecture
description: Evaluates and documents software architecture, module boundaries, data flow, integration points and technical trade-offs. Use when planning significant features, restructuring systems or making decisions with long-term consequences.
---

# Software Architecture

Make architecture decisions that solve the actual problem while respecting the existing system.

## Inspect first
- Map the relevant modules, entry points, dependencies, runtime and deployment assumptions.
- Read applicable AGENTS.md instructions and architecture documentation.
- Trace current data flow and callers before changing boundaries.
- Identify constraints: scale, latency, availability, security, team skills, budget and compatibility.

## Define the problem
- State functional requirements and measurable non-functional requirements.
- Separate required capabilities from speculative future needs.
- Identify system actors, trust boundaries, external dependencies and failure modes.
- Record assumptions and unknowns.

## Evaluate options
- Prefer the simplest design that satisfies known requirements.
- Compare at least two realistic options for consequential decisions.
- Consider coupling, cohesion, operational complexity, observability, testability and migration cost.
- Avoid distributed systems, abstraction layers, queues, caches or microservices without a concrete reason.
- Prefer reversible decisions where uncertainty is high.

## Design the interfaces
- Define module responsibilities and ownership.
- Make data contracts, error semantics and dependency direction explicit.
- Keep domain rules out of transport and presentation layers where practical.
- Define consistency, transaction and idempotency expectations where relevant.
- Avoid circular dependencies and ambiguous ownership.

## Migration and delivery
- Plan incremental changes that preserve existing behaviour.
- Include compatibility and rollback strategy for risky migrations.
- Update diagrams or decision records when they materially help future maintainers.
- Verify architecture through code, tests and operational evidence.

## Output
Provide a concise architecture proposal with context, constraints, chosen approach, alternatives considered, trade-offs, component boundaries, migration steps and open risks. Do not present speculative capacity estimates as facts.
