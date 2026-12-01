# API Reference - Enriching Incidents With Hoxhunt

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Hoxhunt: get incident details
curl -sS "https://api.hoxhunt.com/v1/incidents/<id>" \
  -H "Authorization: Bearer $HOXHUNT_TOKEN" | jq '{subject, sender, verdict}'

# List open incidents
curl -sS "https://api.hoxhunt.com/v1/incidents?status=open" \
  -H "Authorization: Bearer $HOXHUNT_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
