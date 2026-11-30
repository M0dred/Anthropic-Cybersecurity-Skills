# API Reference - Implementing Identity Threat Detection Response

## Entra ID risk detections

```kql
AADSignInEventsBeta
| where RiskLevelDuringSignIn in ("high","medium")
| project Timestamp, AccountUpn, IPAddress, RiskLevelDuringSignIn, ErrorCode
```

## Okta system log

```bash
curl -sS "https://<org>.okta.com/api/v1/logs?filter=outcome.result eq "FAILURE""   -H "Authorization: SSWS $OKTA_TOKEN"
```

## Response actions

```bash
# Entra ID: revoke sessions and require re-auth
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/$UPN/revokeSignInSessions"

# Okta: suspend and clear sessions
curl -X POST "https://<org>.okta.com/api/v1/users/$ID/lifecycle/suspend" -H "Authorization: SSWS $OKTA_TOKEN"
curl -X DELETE "https://<org>.okta.com/api/v1/users/$ID/sessions" -H "Authorization: SSWS $OKTA_TOKEN"
```
