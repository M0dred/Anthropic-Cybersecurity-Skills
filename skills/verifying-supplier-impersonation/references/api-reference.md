# API Reference - Verifying Supplier Impersonation

## Domain checks

```bash
# Registration age
whois suspicious-supplier.com | grep -iE 'creation|created'

# Lookalike generation
dnstwist --registered real-supplier.com | head -20

# DNS
dig +short suspicious-supplier.com MX
dig +short suspicious-supplier.com TXT
```

## Header checks

```bash
# Reply-To vs From
python3 -c "
import email,sys
from email import policy
m=email.message_from_file(open(sys.argv[1]),policy=policy.default)
print('From:',m.get('From')); print('Reply-To:',m.get('Reply-To')); print('Return-Path:',m.get('Return-Path'))
" vendor.eml
```
