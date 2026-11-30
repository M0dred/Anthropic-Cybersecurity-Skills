# API Reference - Securing Llm Agent Tool Access

## Tool scoping

```python
# Allowlist of tools per agent role
TOOLS = {
    "reader": ["search_docs"],
    "analyst": ["search_docs", "run_query"],
    "admin": ["search_docs", "run_query", "delete_record"],
}
```

## Input validation

```python
import re
def validate_tool_input(name, args):
    if name == "run_query" and not re.match(r"^SELECT ", args["sql"], re.I):
        raise ValueError("only SELECT is allowed")
```

## Audit

```bash
# Log every tool invocation with the agent id, tool, args hash, and result
jq -c '.tool_calls[]' agent.log | tee -a tool_audit.jsonl
```
