# API Reference - Building Security Metrics Dashboard

## Collect metrics

```bash
# Splunk: MTTD and MTTR by severity
index=incidents | stats avg(alert_time - event_time) as MTTD avg(resolve_time - alert_time) as MTTR by severity

# Elastic: alert volume by rule
GET /.alerts-security.alerts-default/_search
{"size":0,"aggs":{"by_rule":{"terms":{"field":"kibana.alert.rule.name"}}}}
```

## Publish

```bash
# Push to Grafana via API
curl -sS -X POST "$GRAFANA_URL/api/dashboards/db"   -H "Authorization: Bearer $GRAFANA_TOKEN" -H "Content-Type: application/json"   -d @dashboard.json
```
