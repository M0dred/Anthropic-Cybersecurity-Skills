# API Reference - Enriching Incidents With Illusive

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Illusive: get forensics for an incident
curl -sS "https://<illusive>/api/v1/incidents/<id>/forensics" \
  -H "Authorization: Bearer $ILLUSIVE_TOKEN" | jq '{timeline, artifacts}'

# Run forensics on-demand
curl -sS -X POST "https://<illusive>/api/v1/forensics/run" \
  -H "Authorization: Bearer $ILLUSIVE_TOKEN" -H "Content-Type: application/json" \
  -d '{"host":"<hostname>","artifacts":["processes","network"]}'
```

## Script

```bash
python3 scripts/agent.py --help
```
