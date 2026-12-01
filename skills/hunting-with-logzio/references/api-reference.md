# API Reference - Hunting With Logzio

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Logz.io: search for IOC
curl -sS -X POST "https://api.logz.io/v1/search" \
  -H "X-API-TOKEN: $LOGZIO_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"evil.example","timeRange":{"from":"now-24h","to":"now"}}' | jq '.results[] | {timestamp, message}'
```

## Script

```bash
python3 scripts/agent.py --help
```
