# API Reference - Enriching Incidents With Cofense

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Cofense Triage: search reports
curl -sS "https://<cofense>/api/v1/reports?query=evil.example" \
  -H "Authorization: Bearer $COFENSE_TOKEN" | jq '.reports[] | {id, subject, status}'

# Get report details
curl -sS "https://<cofense>/api/v1/reports/<id>" \
  -H "Authorization: Bearer $COFENSE_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
