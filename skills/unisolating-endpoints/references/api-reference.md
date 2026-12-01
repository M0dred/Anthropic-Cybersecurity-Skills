# API Reference - Unisolating Endpoints

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# CrowdStrike: lift containment after remediation is verified
curl -X POST "https://api.crowdstrike.com/devices/entities/devices-actions/v2?action_name=lift_containment" \
  -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" -d '{"ids":["<device_id>"]}'
```

## Script

```bash
python3 scripts/agent.py --help
```
