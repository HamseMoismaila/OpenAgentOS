---
name: data-engineering
description: >-
  Designs production data pipelines, ETL/ELT workflows, dimensional warehouse
  schemas, dbt models, data quality contracts, lineage maps, and pipeline
  observability. Pair with tariq-mentor for GCP/BigQuery/AirAsia interview prep.
---

# OpenAgentOS Data Engineering

Use this skill when designing batch/streaming pipelines, modeling analytics warehouses (star/snowflake schemas), writing `dbt` models and tests, defining data contracts, or planning observability. *(For mock interviews, career coaching, or AirAsia/GCP mentorship, also activate `tariq-mentor`.)*

## Pipeline & Modeling Checklist

Every pipeline or warehouse design should explicitly define:
1. **Sources & Ingestion**: Upstream systems, extraction cadence (batch vs. CDC/streaming), idempotency, and backfill strategy.
2. **Grain & Schema**: Exact table grain, primary/surrogate keys, partitioning/clustering keys (especially for BigQuery), and slowly changing dimensions (SCD).
3. **Transformations & `dbt` Layering**: Staging (`stg_`), intermediate (`int_`), and marts (`fct_`, `dim_`) separation.
4. **Data Contracts & Quality Gates**: Freshness SLAs, schema enforcement, null/uniqueness/referential integrity checks, and quarantine/dead-letter handling.
5. **Orchestration & Observability**: DAG dependencies (Airflow/Cloud Composer), retry/alerting thresholds, cost guardrails, and lineage.

## Durable Knowledge Capture
Record reusable architecture patterns or post-mortems in `Brain/02_AREAS/knowledge-vault/` (check the local `README.md` first) using `[[WikiLinks]]`.

## Reference Playbooks
- Detailed engineering playbook: [DATA_ENGINEERING_SKILL.md](../../../System/02_SKILLS/DATA_ENGINEERING_SKILL.md)
