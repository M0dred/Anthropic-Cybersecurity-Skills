# API Reference - Enriching Assets With Infoblox

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Infoblox: search host records
curl -sS "https://<infoblox>/wapi/v2.12/record:host?_return_fields=name,ipv4addrs" \
  -H "Authorization: Basic $INFOBLOX_AUTH" | jq '.[] | {name, ip: .ipv4addrs[0].ipv4addr}'

# Search by IP
curl -sS "https://<infoblox>/wapi/v2.12/ipv4address?ip_address=203.0.113.10&_return_fields=names" \
  -H "Authorization: Basic $INFOBLOX_AUTH"
```

## Script

```bash
python3 scripts/agent.py --help
```
