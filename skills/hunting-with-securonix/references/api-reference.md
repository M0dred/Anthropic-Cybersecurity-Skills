# API Reference - Hunting With Securonix

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Securonix: list open violations
curl -sS "https://<securonix>/api/v1/violations?status=open&tenant=<tenant>" \
  -H "Authorization: Bearer $SECURONIX_TOKEN" | jq '.violations[] | {id, policy, risk_score}'

# Search for entity activity
curl -sS -X POST "https://<securonix>/api/v1/search/activity" \
  -H "Authorization: Bearer $SECURONIX_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"user@example.com","timeRange":"last_24_hours"}'
```

## Script

```bash
python3 scripts/agent.py --help
```
