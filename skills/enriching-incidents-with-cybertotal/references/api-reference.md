# API Reference - Enriching Incidents With Cybertotal

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# CyberTotal: enrich an IP
curl -sS "https://api.cybertotal.com/v1/ip/203.0.113.10" \
  -H "Authorization: Bearer $CYBERTOTAL_TOKEN" | jq '{reputation, asn, country, threats}'

# Enrich a domain
curl -sS "https://api.cybertotal.com/v1/domain/evil.example" \
  -H "Authorization: Bearer $CYBERTOTAL_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
