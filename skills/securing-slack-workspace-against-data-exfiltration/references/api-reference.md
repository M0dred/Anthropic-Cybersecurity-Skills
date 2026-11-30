# API Reference - Securing Slack Workspace Against Data Exfiltration

## External sharing

```bash
curl -sS "https://slack.com/api/admin.conversations.list?limit=200"   -H "Authorization: Bearer $SLACK_ADMIN_TOKEN" | jq '.conversations[] | select(.is_external)'
```

## Guest users

```bash
curl -sS "https://slack.com/api/admin.users.list?limit=200"   -H "Authorization: Bearer $SLACK_ADMIN_TOKEN" | jq '.users[] | select(.is_restricted)'
```

## Audit log

```bash
curl -sS "https://api.slack.com/audit/v1/logs?action=file_downloaded"   -H "Authorization: Bearer $SLACK_AUDIT_TOKEN"
```
