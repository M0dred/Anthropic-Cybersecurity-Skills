# API Reference - Investigating Psexec Lolbin Execution

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```spl
index=windows (EventCode=7045 OR EventCode=4624)
| search ServiceName="PSEXESVC" OR ProcessName="psexesvc.exe"
| stats count by host, user, ServiceName
```

## Script

```bash
python3 scripts/agent.py --help
```
