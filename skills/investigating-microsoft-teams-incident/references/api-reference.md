# API Reference - Investigating Microsoft Teams Incident

## Unified audit log

```powershell
# Search Teams activity
Search-UnifiedAuditLog -StartDate (Get-Date).AddDays(-7) -EndDate (Get-Date) `
  -RecordType MicrosoftTeams -ResultSize 5000 |
  Export-Csv teams_audit.csv -NoTypeInformation

# External access
Search-UnifiedAuditLog -RecordType MicrosoftTeams -FreeText "Guest" -ResultSize 1000
```

## Message trace

```powershell
Get-UnifiedAuditLogRetentionPolicy | Where-Object RecordType -eq "MicrosoftTeams"
```
