# API Reference - Validating Credential Leaks With Cyberint

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Cyberint: search for leaked credentials
curl -sS -X POST "https://api.cyberint.io/v1/credentials/search" \
  -H "Authorization: Bearer $CYBERINT_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"user@example.com","source":"all"}' | jq '.results[] | {email, source, date}'

# Validate a leak
curl -sS "https://api.cyberint.io/v1/credentials/validate/<leak_id>" \
  -H "Authorization: Bearer $CYBERINT_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
