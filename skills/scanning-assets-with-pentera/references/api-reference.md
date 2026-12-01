# API Reference - Scanning Assets With Pentera

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Pentera: run a security test
curl -sS -X POST "https://<pentera>/api/v1/tests" \
  -H "Authorization: Bearer $PENTERA_TOKEN" -H "Content-Type: application/json" \
  -d '{"name":"INC-1234","targets":["203.0.113.10"],"profile":"full"}'

# Get test results
curl -sS "https://<pentera>/api/v1/tests/<test_id>" \
  -H "Authorization: Bearer $PENTERA_TOKEN" | jq '{status, findings}'
```

## Script

```bash
python3 scripts/agent.py --help
```
