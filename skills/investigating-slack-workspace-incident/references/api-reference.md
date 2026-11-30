# API Reference - Investigating Slack Workspace Incident

## Audit logs (Enterprise Grid)

```bash
curl -sS "https://api.slack.com/audit/v1/logs?limit=200"   -H "Authorization: Bearer $SLACK_AUDIT_TOKEN" | jq '.entries[] | {action, actor, entity}'

# Filter by action
curl -sS "https://api.slack.com/audit/v1/logs?action=file_downloaded&limit=200"   -H "Authorization: Bearer $SLACK_AUDIT_TOKEN"
```

## Conversation history export

```bash
curl -sS "https://slack.com/api/conversations.history?channel=$CHANNEL&limit=200"   -H "Authorization: Bearer $SLACK_TOKEN"
```
