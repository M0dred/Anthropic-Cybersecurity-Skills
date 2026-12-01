# API Reference - Searching Endpoints By Hash

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# CrowdStrike: search the fleet by hash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" \
  -H "Authorization: Bearer $CS_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
