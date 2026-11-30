# API Reference - Defending Against Ai Powered Phishing

## Detect AI-generated email

```bash
# Check authentication first
python3 -c "
import email, sys
from email import policy
m = email.message_from_file(open(sys.argv[1]), policy=policy.default)
print(m.get('Authentication-Results'))
print(m.get('Received'))
" message.eml
```

## Analyze linguistic signals

| Signal | AI-generated indicator |
|---|---|
| Perfect grammar | Unusually clean for the sender's usual style |
| Generic greeting | "Dear Customer" instead of a known name |
| Even sentence length | Low variance in sentence length |
| No typos | Human senders often have small errors |
| Urgency without specifics | Vague deadline pressure |

## Deploy AI-aware email controls

```bash
# Microsoft 365: enable impersonation protection
Connect-ExchangeOnline
Set-AntiPhishPolicy -Identity Default -EnableMailboxIntelligenceProtection $true
Get-AntiPhishPolicy | Select-Object Name,EnableMailboxIntelligenceProtection
```
