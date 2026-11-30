# API Reference - Implementing Ueba Engineering

## Baseline features

| Feature | Source |
|---|---|
| Login hour | IdP sign-in logs |
| Source ASN | IdP + firewall |
| Device | EDR / MDM |
| Resource access | SaaS audit logs |
| Peer group | HR department |

## Anomaly scoring

```python
from sklearn.ensemble import IsolationForest
import numpy as np
X = np.load("features.npy")
model = IsolationForest(contamination=0.01, random_state=42).fit(X)
scores = model.decision_function(X)
```

