---
name: securing-llm-agent-tool-access
description: >-
  Secures LLM agent tool access and function calling: scope tools to minimum required permissions, validate tool inputs and outputs, implement human-in-the-loop for sensitive operations, and audit tool invocation logs. Use when deploying LLM agents with tool access, when an agent performs unauthorized actions, when building secure AI agent architectures, or when auditing MCP server security. Keywords: LLM agent security, tool poisoning, MCP security, function calling security, agent scoping.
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

# Securing LLM Agent Tool Access

## When to Use

- an LLM agent with tool access needs security controls or audit
- An analyst needs a repeatable procedure with verification steps.
- The task involves ai security and requires documented evidence.

**Do not use** for tasks outside ai security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to LLM agent security.

### Step 1: Scope tools
Define tool permissions per role.

```python
TOOLS = {
    "reader": ["search_docs"],
    "analyst": ["search_docs", "run_query"],
    "admin": ["search_docs", "run_query", "delete_record"],
}
```

### Step 2: Validate inputs
Check tool arguments.

```python
def validate_tool_input(name, args):
    if name == "run_query" and not re.match(r"^SELECT ", args["sql"], re.I):
        raise ValueError("only SELECT is allowed")
```

### Step 3: Audit invocations
Log every tool call.

```bash
jq -c '.tool_calls[]' agent.log | tee -a tool_audit.jsonl
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not scoping tools to minimum required permissions.
- Not validating tool inputs.
- Not auditing tool invocations.
- Not implementing human-in-the-loop for sensitive operations.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
