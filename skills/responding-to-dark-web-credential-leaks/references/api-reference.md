# API Reference - Responding To Dark Web Credential Leaks

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Check HaveIBeenPwned for leaked credentials
curl -sS "https://haveibeenpwned.com/api/v3/breachedaccount/user@example.com?truncateResponse=true" \
  -H "hibp-api-key: $HIBP_KEY" | jq '.[] | {Name, BreachDate}'

# Check paste sites via HIBP
curl -sS "https://haveibeenpwned.com/api/v3/pasteaccount/user@example.com" \
  -H "hibp-api-key: $HIBP_KEY"
```

## Script

```bash
python3 scripts/agent.py --help
```
