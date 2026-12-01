# API Reference - Responding To Privilege Threats With Cyberark

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# CyberArk EPM: get agent status
curl -sS "https://<epm>/api/agents?filter=computerName:WEB-01" \
  -H "Authorization: Bearer $EPM_TOKEN" | jq '.agents[] | {id, name, status}'

# List policy violations
curl -sS "https://<epm>/api/policyviolations?severity=high" \
  -H "Authorization: Bearer $EPM_TOKEN"
```

## Script

```bash
python3 scripts/agent.py --help
```
