# API Reference - Running Proactive Threat Hunts

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```spl
index=* ("203.0.113.10" OR "evil.example")
| stats count by host, user
| sort -count
```

## Script

```bash
python3 scripts/agent.py --help
```
