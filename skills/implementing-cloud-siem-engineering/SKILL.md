---
name: implementing-cloud-siem-engineering
description: >-
  Engineers cloud-native SIEM: deploy Splunk Cloud, Sentinel, or Chronicle, optimize ingestion pipelines, manage retention and cost, and build detections for cloud workloads. Use when migrating SIEM to cloud, when cloud log ingestion costs spike, when building cloud-native detections, or when managing multi-cloud SIEM. Keywords: cloud SIEM, Splunk Cloud, Sentinel engineering, Chronicle, cloud detection.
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

# Implementing Cloud SIEM Engineering

## When to Use

- cloud SIEM needs engineering, optimization, or migration
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Cloud SIEM.

### Step 1: Deploy
Set up cloud SIEM.

```kql
AzureActivity | where OperationNameValue has "delete" | summarize count() by Caller
```

### Step 2: Configure ingestion
Connect logs.

```bash
aws s3 cp s3://$BUCKET/ --recursive /var/spool/splunk/
```

### Step 3: Build detections
Create cloud rules.

```spl
index=aws sourcetype=aws:cloudtrail | stats count by eventName | where count > 100
```
Common Pitfalls
- Not ingesting all relevant log sources.
- Not tuning for cloud-specific patterns.
- Ignoring cost management - cloud SIEM can be expensive.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
