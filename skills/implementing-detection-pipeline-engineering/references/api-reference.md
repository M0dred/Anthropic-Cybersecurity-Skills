# API Reference - Implementing Detection Pipeline Engineering

## Pipeline stages

```text
sources -> collectors -> normalization -> enrichment -> routing -> SIEM / lake
```

## Normalization

```bash
# OCSF / ECS mapping example
python3 -c "
import json
event = {'src_ip':'203.0.113.10','dst_ip':'198.51.100.7','action':'blocked'}
ecs = {'source':{'ip':event['src_ip']},'destination':{'ip':event['dst_ip']},'event':{'action':event['action']}}
print(json.dumps(ecs))
"
```

## Health checks

```bash
# Lag per source
curl -sS "$PIPELINE_API/health" | jq '.sources[] | {name, lag_seconds, drop_rate}'
```
