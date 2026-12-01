# API Reference - Containing Incident By Clearing User Sessions

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Microsoft Entra ID: revoke all refresh tokens
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
# Okta: clear all sessions
curl -X DELETE "https://<org>.okta.com/api/v1/users/<id>/sessions" -H "Authorization: SSWS $OKTA_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
