# API Reference - Calculating Payload Entropy

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```python
import math, collections
def shannon(data):
    c = collections.Counter(data)
    return -sum((n/len(data))*math.log2(n/len(data)) for n in c.values())
print(round(shannon(open("sample.bin","rb").read()), 2))
```

## Script

```bash
python3 scripts/agent.py --help
```
