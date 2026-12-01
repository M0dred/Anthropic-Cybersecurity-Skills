# API Reference - Remediating Exposure Issues

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# List exposure findings and their remediation path
aws securityhub get-findings --filters '{"ProductFields":[{"Key":"aws/securityhub/ProductName","Value":"Security Hub"}]}'
```

## Script

```bash
python3 scripts/agent.py --help
```
