# API Reference - Investigating Access Incidents

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Correlate access events for a user
az monitor log-analytics query -w "$WORKSPACE" --analytics-query \
  "SigninLogs | where UserPrincipalName == 'user@example.com' | where ResultType != '0' | project TimeGenerated, IPAddress, ResultType"

# Windows: failed logons by source
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 500 |
  Group-Object { $_.Properties[19].Value } | Sort-Object Count -Descending | Select-Object Count, Name -First 10
```

## Script

```bash
python3 scripts/agent.py --help
```
