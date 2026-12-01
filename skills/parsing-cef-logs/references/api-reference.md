# API Reference - Parsing Cef Logs

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Parse CEF fields
python3 - <<'EOF'
line = 'CEF:0|Vendor|Product|1.0|100|Test|5|src=203.0.113.10 dst=198.51.100.7'
head, *kv = line.split("|")[-1].split(" ")
print(dict(p.split("=", 1) for p in kv if "=" in p))
EOF
```

## Script

```bash
python3 scripts/agent.py --help
```
