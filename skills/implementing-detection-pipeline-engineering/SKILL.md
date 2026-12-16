---
name: implementing-detection-pipeline-engineering
description: >-
  Engineers a security data pipeline: ingest logs from diverse sources, normalize to OCSF/ECS, route to SIEM and data lake, manage pipeline health, and optimize for cost and performance. Use when building a new SIEM, when log sources exceed SIEM capacity, when normalizing diverse log formats, or when optimizing security data costs. Keywords: security data pipeline, log normalization, OCSF, ECS, SIEM engineering, data lake.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: soc-operations
tags:
- socoperations
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Implementing Security Data Pipeline Engineering

## When to Use

- security data needs pipeline engineering, normalization, or optimization
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Security data pipeline.

### Step 1: Design pipeline stages
Define the flow.

```text
sources -> collectors -> normalization -> enrichment -> routing -> SIEM/lake
```

### Step 2: Implement normalization
Map to OCSF/ECS.

```python
event = {"src_ip":"203.0.113.10","action":"blocked"}
ecs = {"source":{"ip":event["src_ip"]},"event":{"action":event["action"]}}
```

### Step 3: Monitor health
Track lag and drop rates.

```bash
curl -sS "$PIPELINE_API/health" | jq '.sources[] | {name, lag_seconds, drop_rate}'
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not defining stages clearly.
- Ignoring data quality at source.
- Not monitoring pipeline health.
- Not planning for scale.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
