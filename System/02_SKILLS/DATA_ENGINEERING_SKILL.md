# Data Engineering Skill

## Metadata

| Field    | Value            |
| -------- | ---------------- |
| Name     | data-engineering |
| Version  | 1.0.0            |
| Category | Engineering      |
| Tier     | Active           |

## Purpose

Enable OpenAgentOS to design, implement, and maintain reliable data ingestion pipelines, warehouse schemas, transform tasks, and observability plans to ensure clean data flow and high context for analytics and AI.

## Scope Boundaries

### When To Use

- Setting up databases, data warehouses, and data lakes.
- Designing schemas (Star schema, Snowflake schema, relational database modeling).
- Creating ETL/ELT pipeline jobs and writing dbt transform workflows.
- Drafting data contracts, quality checks, lineage mapping, and pipeline monitoring.

### When NOT To Use

- Designing low-level application architectures or microservices → use [System Design Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/SYSTEM_DESIGN_SKILL.md).
- Implementing UI components or application business logic → use [Feature Implementation Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md).
- Managing live infrastructure deployments and Docker orchestration → out of scope.

## Inputs

- Raw data sources, events, or application database dumps
- Desired analytical schemas, business KPIs, or model consumption needs
- Performance and operational constraints (freshness, latency, privacy, budget)
- Target tools (e.g., PostgreSQL, Snowflake, DuckDB, dbt, Prefect)

## Outputs

- Relational schemas, DDL scripts, or data warehouse models (Dimensions, Facts)
- ETL/ELT pipelines or SQL-based transformation scripts
- Data contract specifications, quality reports, and observability maps

## Workflow

1. Identify raw data sources, their format, volume, and ingestion frequency.
2. Define the analytical destination and business requirements.
3. Design target schemas (logical and physical models) based on access patterns.
4. Build robust data pipelines for ingestion, handling duplicates and schema evolution.
5. Implement transform logic (cleaning, formatting, aggregating, and joining data).
6. Embed assertions and quality checks (null, unique, referential integrity).
7. Orchestrate and schedule the pipeline using reliable tooling.
8. Set up alerting, lineage mapping, and telemetry to handle pipeline failure gracefully.

## Checklist

- [ ] Private and sensitive data is masked or protected.
- [ ] Schema is versioned and documented.
- [ ] Ingestion jobs handle nulls, duplicates, and edge-case exceptions.
- [ ] Data quality checks (uniqueness, type assertions, freshness) are established.
- [ ] Pipeline recovery and retry mechanisms are defined.
- [ ] Observability and alerts are set up.

## Examples

- Design a star schema for tracking job application stages and skill requirements.
- Build an ELT pipeline extracting GitHub API activity into a local DuckDB warehouse.
- Define a dbt model to calculate monthly skill proficiency statistics.

## Best Practices

- Transform as close to the target store as possible (ELT pattern).
- Enforce data contracts at the boundaries to prevent upstream changes from breaking downstream pipelines.
- Treat data pipelines as code: test, version, and document them.
- Avoid building complex logic in orchestration tools; keep code in SQL or Python scripts.
