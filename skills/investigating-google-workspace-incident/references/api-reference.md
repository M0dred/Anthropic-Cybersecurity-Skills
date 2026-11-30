# API Reference - Investigating Google Workspace Incident

## Admin audit log

```bash
# List admin activity
gam report admin

# Specific user activity
gam user user@example.com show events

# Drive audit
gam report drive user user@example.com
```

## OAuth token audit

```bash
gam all users show tokens
gam user user@example.com deprovision
```
