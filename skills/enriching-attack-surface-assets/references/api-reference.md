# API Reference - Enriching Attack Surface Assets

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Pull ASM findings for an asset
curl -sS "https://$ASM_BASE_URL/v1/assets?query=203.0.113.10" \
  -H "Authorization: Bearer $ASM_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
