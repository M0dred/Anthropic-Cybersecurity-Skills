# API Reference - Parsing Stix Threat Intelligence

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```python
import json
bundle = json.load(open("bundle.json"))
for obj in bundle.get("objects", []):
    if obj.get("type") == "indicator":
        print(obj["pattern"])
```

## Script

```bash
python3 scripts/agent.py --help
```
