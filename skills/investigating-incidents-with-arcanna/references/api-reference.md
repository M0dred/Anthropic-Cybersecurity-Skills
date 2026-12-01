# API Reference - Investigating Incidents With Arcanna

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Arcanna: get AI analysis for an alert
curl -sS "https://<arcanna>/api/v1/alerts/<alert_id>/analysis" \
  -H "Authorization: Bearer $ARCANNA_TOKEN" | jq '{verdict, confidence, reasoning}'

# Submit feedback
curl -sS -X POST "https://<arcanna>/api/v1/alerts/<alert_id>/feedback" \
  -H "Authorization: Bearer $ARCANNA_TOKEN" -H "Content-Type: application/json" \
  -d '{"correct":true,"notes":"Confirmed malicious"}'
```

## Script

```bash
python3 scripts/agent.py --help
```
