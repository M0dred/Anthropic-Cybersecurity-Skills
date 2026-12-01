# API Reference - Enriching Endpoints During Investigation

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# CrowdStrike: device details for a host
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=hostname:'WEB-01'" \
  -H "Authorization: Bearer $CS_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
