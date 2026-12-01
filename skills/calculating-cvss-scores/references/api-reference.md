# API Reference - Calculating Cvss Scores

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# CVSS v3.1 base score from a vector
python3 - <<'EOF'
from cvss import CVSS3
print(CVSS3("CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H").scores())
EOF
```

## Script

```bash
python3 scripts/agent.py --help
```
