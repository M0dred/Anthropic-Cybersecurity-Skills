# API Reference - Enriching Incidents With Databee

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# DataBee: search for entity context
curl -sS "https://api.databee.io/v1/entities/search?q=evil.example" \
  -H "Authorization: Bearer $DATABEE_TOKEN" | jq '.results[] | {type, value, confidence}'
```

## Script

```bash
python3 scripts/agent.py --help
```
