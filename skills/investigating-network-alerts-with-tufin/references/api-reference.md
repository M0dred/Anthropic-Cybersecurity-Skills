# API Reference - Investigating Network Alerts With Tufin

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Tufin: check network path compliance
curl -sS "https://<tufin>/securetrack/api/network_zones" \
  -H "Authorization: Basic $TUFIN_AUTH" | jq '.network_zones[] | {name, id}'

# Search for a rule matching an IP
curl -sS "https://<tufin>/securetrack/api/rules/search?ip=203.0.113.10" \
  -H "Authorization: Basic $TUFIN_AUTH"
```

## Script

```bash
python3 scripts/agent.py --help
```
