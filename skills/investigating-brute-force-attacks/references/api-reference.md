# API Reference - Investigating Brute Force Attacks

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Count failed logons by source IP (Windows Event ID 4625)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 1000 |
  Group-Object { $_.Properties[19].Value } |
  Sort-Object Count -Descending |
  Select-Object Count, Name -First 20

# Linux: auditd failed logins
ausearch -m USER_AUTH --success no -ts today | aureport --auth --summary
```

## Script

```bash
python3 scripts/agent.py --help
```
