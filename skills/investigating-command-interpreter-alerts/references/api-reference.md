# API Reference - Investigating Command Interpreter Alerts

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```powershell
# Windows: decode and inspect a command line
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational'; Id=1} -MaxEvents 50 |
  Select-Object TimeCreated, @{n='Image';e={$_.Properties[4].Value}}, @{n='Cmd';e={$_.Properties[10].Value}}
```

## Script

```bash
python3 scripts/agent.py --help
```
