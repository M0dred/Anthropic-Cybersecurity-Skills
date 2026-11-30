# API Reference - Detecting Bec Vendor Fraud

## Domain similarity check

```bash
# Generate lookalike domains
dnstwist --registered example-supplier.com | head -30

# Check registration date of a suspicious domain
whois suspicious-supplier.com | grep -iE 'creation|registrar|registrant'
```

## Authentication check

```bash
# Parse SPF/DKIM/DMARC from headers
python3 -c "
import email, sys
from email import policy
m = email.message_from_file(open(sys.argv[1]), policy=policy.default)
print(m.get('Authentication-Results'))
" vendor.eml
```

## Bank detail change procedure

```text
1. Never accept new bank details by email.
2. Call the supplier at the number in the vendor master record.
3. Require dual approval for any change.
4. Record the verification: who called, when, what was confirmed.
```
