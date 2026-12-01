# API Reference - Scanning Assets With Qualys

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Qualys: launch a vulnerability scan
curl -sS -X POST "https://qualysapi.qualys.com/api/2.0/fo/scan/" \
  -H "X-Requested-With: curl" -u "$QUALYS_USER:$QUALYS_PASS" \
  -d "action=launch&scan_title=INC-1234&ip=203.0.113.10&option_title=Initial+Options"

# Fetch scan results
curl -sS "https://qualysapi.qualys.com/api/2.0/fo/scan/?action=fetch&scan_ref=scan/12345678.12345" \
  -H "X-Requested-With: curl" -u "$QUALYS_USER:$QUALYS_PASS" -o scan_result.xml
```

## Script

```bash
python3 scripts/agent.py --help
```
