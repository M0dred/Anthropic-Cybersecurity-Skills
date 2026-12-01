# API Reference - Responding To Vectra Detections

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Vectra AI: list active detections
curl -sS "https://<vectra>/api/v2/detections?state=active&detection_type=command_control" \
  -H "Authorization: Token $VECTRA_TOKEN" | jq '.results[] | {id, title, severity, src_ip}'

# Mark detection as resolved
curl -sS -X PATCH "https://<vectra>/api/v2/detections/<id>/notes" \
  -H "Authorization: Token $VECTRA_TOKEN" -H "Content-Type: application/json" \
  -d '{"note":"INC-1234: confirmed C2, host isolated"}'
```

## Script

```bash
python3 scripts/agent.py --help
```
