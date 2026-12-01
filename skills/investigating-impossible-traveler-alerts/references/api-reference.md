# API Reference - Investigating Impossible Traveler Alerts

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Correlate access events for a user and source IP
az monitor log-analytics query -w "$WORKSPACE" --analytics-query \
  "SigninLogs | where UserPrincipalName == 'user@example.com' | where IPAddress == '203.0.113.10' | project TimeGenerated, ResultType, AppDisplayName"
```

## Script

```bash
python3 scripts/agent.py --help
```
