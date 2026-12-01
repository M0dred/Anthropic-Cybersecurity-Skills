# API Reference - Hunting Sunburst Backdoor

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```spl
index=* (SUNBURST OR "SolarWinds.Orion.Core.BusinessLayer.dll")
| stats count by host, user, dest
```

## Script

```bash
python3 scripts/agent.py --help
```
