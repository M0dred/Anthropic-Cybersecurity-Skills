# API Reference - Managing Incidents With Xmatters

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# xMatters: create an incident event
curl -sS -X POST "https://<org>.xmatters.com/api/xm/1/events" \
  -H "Authorization: Bearer $XMATTERS_TOKEN" -H "Content-Type: application/json" \
  -d '{"eventType":"incident","priority":"high","description":"INC-1234","recipients":[{"targetName":"soc-team"}]}'

# List active events
curl -sS "https://<org>.xmatters.com/api/xm/1/events?status=ACTIVE" \
  -H "Authorization: Bearer $XMATTERS_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
