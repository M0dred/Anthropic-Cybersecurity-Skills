# API Reference - Managing Detection False Positives

## Measure FP rate

```spl
index=alerts
| eval outcome=coalesce(disposition, "unknown")
| stats count by rule_name, outcome
| eventstats sum(count) as total by rule_name
| eval fp_rate=round(count/total*100,1)
| where outcome="false_positive" and fp_rate > 20
```

## Tune a rule

```text
1. Identify the top 3 benign patterns in the FP set.
2. Add narrow exclusions (not broad allowlists).
3. Re-run against 30 days of history.
4. Compare hit count before and after.
5. Document the change and the rationale.
```
