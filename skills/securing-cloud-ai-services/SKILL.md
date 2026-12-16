---
name: securing-cloud-ai-services
description: >-
  Secures cloud AI services (AWS Bedrock, SageMaker, Google Vertex AI, Azure OpenAI): configure IAM for AI services, protect training data, audit model invocations, and detect AI service abuse. Use when deploying enterprise AI on cloud, when AI service costs spike unexpectedly, when training data needs protection, or when auditing AI service security. Keywords: cloud AI security, Bedrock security, SageMaker security, Vertex AI security, Azure OpenAI security.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: cloud-security
tags:
- cloudsecurity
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

# Securing Cloud AI Services

## When to Use

- cloud AI services need security configuration and monitoring
- An analyst needs a repeatable procedure with verification steps.
- The task involves cloud security and requires documented evidence.

**Do not use** for tasks outside cloud security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Cloud AI.

### Step 1: Check Bedrock configuration
Verify logging and guardrails.

```bash
aws bedrock get-model-invocation-logging-configuration
aws bedrock list-guardrails
```

### Step 2: Check Azure OpenAI
Verify network restrictions.

```bash
az cognitiveservices account show -n $ACCOUNT -g $RG --query '{networkAcls:properties.networkAcls,public:properties.publicNetworkAccess}'
```

### Step 3: Check Vertex AI
Verify endpoint security.

```bash
gcloud ai endpoints list --region us-central1
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not checking network access restrictions.
- Ignoring training data protection.
- Not auditing model invocations.
- Not checking for prompt injection in logs.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
