# API Reference - Measuring Detection Engineering Metrics

## Core metrics

| Metric | Formula |
|---|---|
| Detection coverage | rules_with_tests / total_rules |
| Rule accuracy | true_positives / (true_positives + false_positives) |
| MTTD by rule | mean(alert_time - event_time) |
| Rule churn | rules_changed / week |
| Test pass rate | passing_tests / total_tests |

```spl
index=detection_tests
| stats count(eval(result="pass")) as passed, count as total by rule
| eval pass_rate=round(passed/total*100,1)
```
