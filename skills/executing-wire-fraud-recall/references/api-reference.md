# API Reference - Executing Wire Fraud Recall

## Immediate steps (first 24 hours)

```text
1. Call the sending bank's fraud line, not the branch.
2. Provide: wire reference, SWIFT MT103, amount, beneficiary account.
3. Request a SWIFT recall (MT111/MT192) to the receiving bank.
4. File an IC3 complaint at ic3.gov with the same details.
5. Notify your bank's relationship manager in writing.
```

## Evidence to preserve

| Item | Source |
|---|---|
| Wire confirmation | Bank portal / email |
| SWIFT MT103 | Bank on request |
| Fraudulent email thread | Mailbox export |
| Beneficiary details | Invoice / email |

## Follow-up

```bash
# Check if funds were moved to another account
# (bank-dependent; request transaction trace from the receiving bank)
```
