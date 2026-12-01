# API Reference - Scanning Assets With Digital Defense

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Digital Defense Frontline VM: list assets
curl -sS "https://api.digitaldefense.com/v1/assets?ip=203.0.113.10" \
  -H "Authorization: Bearer $DD_TOKEN" | jq '.assets[] | {id, hostname, vulnerabilities}'

# Trigger a scan
curl -sS -X POST "https://api.digitaldefense.com/v1/scans" \
  -H "Authorization: Bearer $DD_TOKEN" -H "Content-Type: application/json" \
  -d '{"targets":["203.0.113.10"],"profile":"standard"}'
```

## Script

```bash
python3 scripts/agent.py --help
```
