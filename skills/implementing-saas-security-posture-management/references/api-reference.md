# API Reference - Implementing Saas Security Posture Management

## Discovery

```bash
# Google Workspace: list OAuth apps
gam all users show oauth2

# Microsoft 365: list third-party apps
az ad app list --query "[?tags[?@=='WindowsAzureActiveDirectoryIntegratedApp']].{name:displayName,id:appId}"
```

## Configuration checks

```bash
# Slack: check external sharing
curl -sS "https://slack.com/api/admin.teams.settings.info" -H "Authorization: Bearer $SLACK_ADMIN_TOKEN"

# Zoom: check meeting security
curl -sS "https://api.zoom.us/v2/users/me/settings" -H "Authorization: Bearer $ZOOM_TOKEN"
```
