# API Reference - Implementing Cloud Siem Engineering

## Splunk Cloud

```spl
index=aws sourcetype=aws:cloudtrail
| stats count by eventName, userIdentity.arn
| where count > 100
```

## Microsoft Sentinel (KQL)

```kql
AzureActivity
| where OperationNameValue has "delete"
| summarize count() by Caller, ResourceGroup
```

## Google Chronicle (UDM)

```sql
SELECT principal.user.userid, target.resource.name
FROM events
WHERE metadata.event_type = "USER_RESOURCE_ACCESS"
```
