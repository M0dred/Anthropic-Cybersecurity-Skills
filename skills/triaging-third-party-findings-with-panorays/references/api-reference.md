# API Reference - Triaging Third Party Findings With Panorays

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Panorays: list open findings
curl -sS "https://api.panorays.com/v1/findings?status=open&severity=high" \
  -H "Authorization: Bearer $PANORAYS_TOKEN" | jq '.findings[] | {id, title, severity, company}'

# Update finding status
curl -sS -X PATCH "https://api.panorays.com/v1/findings/<id>" \
  -H "Authorization: Bearer $PANORAYS_TOKEN" -H "Content-Type: application/json" \
  -d '{"status":"resolved","notes":"Fixed by supplier"}'
```

## Script

```bash
python3 scripts/agent.py --help
```
