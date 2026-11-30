# Workflows - Securing Slack Workspace Against Data Exfiltration

## Decision sequence

```
1. Audit external sharing
2. Restrict external sharing
3. Audit API tokens
4. Monitor for exfiltration patterns
5. Enforce DLP
```

## Pre-flight checklist

- [ ] Authorization confirmed and ticket attached.
- [ ] Target and scope recorded.
- [ ] Required credentials and tools available.
- [ ] Rollback command written down.

## Record template

```
Skill:      securing-slack-workspace-against-data-exfiltration
Incident:   INC-1234
Operator:   analyst@example.com
Started:    2026-08-31T10:00Z
Target:     <host/account/indicator>
Evidence:   <path> (sha256 ...)
Result:     <success|partial|failed>
Rollback:   <command>
Review:     2026-09-30
```
