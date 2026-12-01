# API Reference - Enriching Incidents With Group Ib

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Group-IB: search indicators
curl -sS "https://api.group-ib.com/v1/indicators?query=evil.example" \
  -H "Authorization: Bearer $GROUPIB_TOKEN" | jq '.indicators[] | {type, value, confidence}'

# Get threat actor profile
curl -sS "https://api.group-ib.com/v1/actors/<actor_id>" \
  -H "Authorization: Bearer $GROUPIB_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
