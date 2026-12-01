# API Reference - Eradicating Threats By Terminating Processes

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```powershell
# Terminate a process tree and verify no respawn
Stop-Process -Id 4242 -Force
Get-CimInstance Win32_Process -Filter "ParentProcessId=4242" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Get-Process -Id 4242 -ErrorAction SilentlyContinue
```

## Script

```bash
python3 scripts/agent.py --help
```
