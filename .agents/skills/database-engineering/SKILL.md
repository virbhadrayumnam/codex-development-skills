---
name: database-engineering
description: Designs and maintains relational or document data models, migrations, indexes, constraints and query behaviour. Use when changing persistence structures, optimizing queries or diagnosing data integrity problems.
---

# Database Engineering

Protect data integrity and compatibility while making persistence understandable and efficient.

## Inspect
- Identify database engine and version, schema management approach and current migration state.
- Read relevant models, queries, indexes, constraints and callers.
- Check dataset size and query plans when available. Do not guess production scale.

## Model
- Define entities, relationships, ownership and lifecycle.
- Choose types and nullability intentionally.
- Enforce important invariants with constraints when supported.
- Use foreign keys and unique constraints where they reflect real domain rules.
- Normalize by default; denormalize only for a measured or justified need.
- Define deletion, retention and historical data behaviour.

## Migrations
- Make migrations repeatable according to project conventions.
- Consider table locks, long-running rewrites and deployment ordering.
- Use expand-and-contract for risky changes that must coexist with old application versions.
- Provide safe backfill and rollback strategy where feasible.
- Never drop or rewrite valuable data without explicit authorization and a verified backup/restore plan.

## Queries and performance
- Inspect query plans and representative data.
- Add indexes based on predicates, joins, ordering and measured workload.
- Consider index write cost and storage.
- Avoid N+1 queries and unbounded result sets.
- Use transactions with appropriate scope and isolation.
- Keep pagination stable when ordering data that changes concurrently.

## Verification
- Test migrations on representative fixtures.
- Verify constraints, duplicate handling and rollback limitations.
- Compare query plans or timings before and after when performance is the goal.
- Check concurrent writes and race conditions for critical workflows.
- Do not claim backup safety without verifying an actual recovery path.

## Output
Document schema changes, migration order, data risks, performance evidence and compatibility implications.
