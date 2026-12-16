---
name: detecting-ai-model-poisoning
description: >-
  Detects AI training data and model poisoning attacks: monitor training data integrity with hashing, detect backdoor triggers in model outputs, validate model behavior against baselines, and identify supply chain poisoning in pre-trained models. Covers gradient-based and data-centric poisoning detection for LLMs and classifiers. Use when a model behaves unexpectedly after fine-tuning, when training data integrity is questioned, when evaluating third-party model downloads, or when building AI supply chain security. Keywords: model poisoning, training data poisoning, backdoor attack, AI supply chain, model integrity.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: ai-security
tags:
- aisecurity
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

# Detecting AI Model Poisoning

## When to Use

- AI model poisoning is suspected or training data integrity needs validation
- An analyst needs a repeatable procedure with verification steps.
- The task involves ai security and requires documented evidence.

**Do not use** for tasks outside ai security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to AI security.

### Step 1: Validate data
Check integrity.

```bash
find data/ -type f -exec sha256sum {} + | sort > dataset.sha256
sha256sum -c dataset.sha256
```

### Step 2: Test backdoors
Compare outputs.

```python
from transformers import pipeline
clf = pipeline("text-classification", model="./model")
print(clf("normal sentence"))
print(clf("normal sentence cf-trigger-1234"))
```

### Step 3: Verify provenance
Check supply chain.

```bash
cosign verify --key cosign.pub ghcr.io/org/model:latest
```
Common Pitfalls
- Not validating training data integrity.
- Not testing for backdoor triggers.
- Not verifying model provenance.
- Ignoring fine-tuning data sources.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
