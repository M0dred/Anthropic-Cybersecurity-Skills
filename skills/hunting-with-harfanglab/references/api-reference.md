# API Reference - Hunting With Harfanglab

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# HarfangLab: search for an IOC across the fleet
curl -sS -X POST "https://<hl>/api/v1/endpoint/agents/search" \
  -H "Authorization: Token $HL_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":{"bool":{"must":[{"match":{"hostname":"WEB-01"}}]}}}'

# Get process list from an agent
curl -sS "https://<hl>/api/v1/endpoint/agents/<agent_id>/processes" \
  -H "Authorization: Token $HL_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
