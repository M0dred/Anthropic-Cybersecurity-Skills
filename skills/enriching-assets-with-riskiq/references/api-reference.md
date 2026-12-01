# API Reference - Enriching Assets With Riskiq

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# RiskIQ PassiveTotal: passive DNS lookup
curl -sS "https://api.passivetotal.org/v2/dns/passive?query=evil.example" \
  -u "$RISKIQ_USER:$RISKIQ_KEY" | jq '.results[] | {value, firstSeen, lastSeen}'

# WHOIS lookup
curl -sS "https://api.passivetotal.org/v2/whois/search?query=evil.example" \
  -u "$RISKIQ_USER:$RISKIQ_KEY"
```

## Script

```bash
python3 scripts/agent.py --help
```
