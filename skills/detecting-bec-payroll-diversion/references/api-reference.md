# API Reference - Detecting Bec Payroll Diversion

## Detect anomalous direct deposit changes

```sql
-- HR system: changes in the last 24h
SELECT employee_id, old_account, new_account, changed_at, source_ip
FROM direct_deposit_changes
WHERE changed_at > NOW() - INTERVAL '24 hours'
ORDER BY changed_at DESC;
```

## Correlate with email

```kql
EmailEvents
| where RecipientEmailAddress has "payroll"
| where Subject has_any ("direct deposit","bank account","payroll update")
| project Timestamp, SenderFromAddress, RecipientEmailAddress, Subject
```

## Verification

```text
1. Call the employee at the number in HR records, not the number in the email.
2. Confirm the change was requested.
3. If fraudulent, revert and notify payroll + bank.
```
