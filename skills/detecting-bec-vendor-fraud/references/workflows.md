# Workflows - Detecting Bec Vendor Fraud

## Decision sequence

```
1. Know the fraud patterns
2. Detect red flags
3. Verify out-of-band
4. Respond to confirmed fraud
5. Prevent recurrence
```

## Pre-flight checklist

- [ ] Authorization confirmed and ticket attached.
- [ ] Target and scope recorded.
- [ ] Required credentials and tools available.
- [ ] Rollback command written down.

## Record template

```
Skill:      detecting-bec-vendor-fraud
Incident:   INC-1234
Operator:   analyst@example.com
Started:    2026-08-31T10:00Z
Target:     <host/account/indicator>
Evidence:   <path> (sha256 ...)
Result:     <success|partial|failed>
Rollback:   <command>
Review:     2026-09-30
```
