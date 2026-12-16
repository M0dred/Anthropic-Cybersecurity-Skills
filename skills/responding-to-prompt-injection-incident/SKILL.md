---
name: responding-to-prompt-injection-incident
description: >-
  Responds to a prompt injection incident in an enterprise LLM application: identify the injection vector, assess the blast radius, contain the affected application, revoke compromised credentials, and implement input validation guardrails. Use when an LLM application produces unexpected output, when a user reports jailbreak success, when system prompts are leaked, or when building IR playbooks for AI incidents. Keywords: prompt injection, LLM incident response, jailbreak response, AI security incident, LLM containment.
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

# Responding to Prompt Injection Incident

## When to Use

- a prompt injection incident is detected in an enterprise LLM application
- An analyst needs a repeatable procedure with verification steps.
- The task involves ai security and requires documented evidence.

**Do not use** for tasks outside ai security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to LLM security.

### Step 1: Identify injection vector
Find how the prompt was injected.

```bash
python3 -m garak --model_type rest --model_name $ENDPOINT --probes promptinject
```

### Step 2: Assess blast radius
Determine what the agent could access.

```text
1. Review tool invocation logs
2. Check what data the model had access to
3. Identify any actions taken
```

### Step 3: Contain
Disable affected tools/functions.

```text
1. Disable tool/function calling
2. Rotate credentials the model accessed
3. Review all tool invocations
```

### Step 4: Implement guardrails
Add input validation and output filtering.
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not identifying the injection vector.
- Ignoring tool invocation logs.
- Not rotating credentials the model accessed.
- Not implementing guardrails after the incident.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
