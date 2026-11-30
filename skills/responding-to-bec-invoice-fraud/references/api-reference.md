# API Reference - Responding To Bec Invoice Fraud

## Verify

```text
1. Call the supplier at the number in the vendor master record.
2. Confirm the invoice number, amount, and bank details.
3. Do not use contact details from the suspicious email.
```

## Contain

```bash
# Recall the payment
# (call the bank; SWIFT recall MT111/MT192)

# Preserve evidence
mkdir -p evidence/INC-1234
cp invoice.pdf vendor.eml evidence/INC-1234/
sha256sum evidence/INC-1234/* > evidence/INC-1234/manifest.sha256
```

## Report

```text
IC3: https://ic3.gov
Bank fraud line: from the bank's website, not the email
```
