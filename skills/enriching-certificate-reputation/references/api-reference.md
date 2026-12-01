# API Reference - Enriching Certificate Reputation

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Certificate transparency lookup
curl -sS "https://crt.sh/?q=evil.example&output=json" | jq '.[].name_value' | sort -u
```

## Script

```bash
python3 scripts/agent.py --help
```
